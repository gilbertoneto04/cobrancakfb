#!/usr/bin/env python3
"""
Sistema de Cobrança Automática via Telegram
Envia mensagens de cobrança personalizadas para clientes usando sua conta do Telegram
"""

import sys
import json
import os
import re
from pathlib import Path
from typing import Optional, Dict, List
import asyncio
from datetime import datetime

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTextEdit, QTableWidget,
    QTableWidgetItem, QMessageBox, QTabWidget, QGroupBox,
    QFormLayout, QCheckBox, QProgressBar, QHeaderView, QFileDialog,
    QSpinBox, QDoubleSpinBox
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QTimer
from PyQt6.QtGui import QFont, QColor

from telethon import TelegramClient
from telethon.errors import SessionPasswordNeededError, FloodWaitError
from telethon.tl.types import User
import pandas as pd
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build


# Configurações
CONFIG_FILE = "config.json"
SESSION_FILE = "telegram_session"
SCOPES = ['https://www.googleapis.com/auth/spreadsheets.readonly']


class ConfigManager:
    """Gerencia as configurações do aplicativo"""
    
    def __init__(self):
        self.config_path = Path(CONFIG_FILE)
        self.default_config = {
            "api_id": "",
            "api_hash": "",
            "phone_number": "",
            "spreadsheet_url": "https://docs.google.com/spreadsheets/d/1PC_ROM8KLx6AmBXhtVER9xojv21OJ37j4k9rRXszdw4/edit?gid=699307728#gid=699307728",
            "sheet_name": "Resultados Clientes",
            "valor_unidade": 100.0,
            "coluna_nome": "Nome",
            "coluna_resultado": "Resultado",
            "mensagem_template": """Olá {nome}! 👋

📊 Resultado do período:
💰 Lucro: {resultado_u} unidades
💵 Valor a pagar: R$ {valor_reais}

📋 Confira a planilha completa: {link_planilha}

Aguardo seu pagamento. Qualquer dúvida, estou à disposição!""",
            "clientes_selecionados": [],
            "enviar_apenas_positivos": True
        }
        
    def load(self) -> Dict:
        """Carrega configurações do arquivo"""
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    loaded = json.load(f)
                    # Mescla com defaults para adicionar novos campos
                    config = self.default_config.copy()
                    config.update(loaded)
                    return config
            except Exception as e:
                print(f"Erro ao carregar config: {e}")
                return self.default_config.copy()
        return self.default_config.copy()
    
    def save(self, config: Dict):
        """Salva configurações no arquivo"""
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Erro ao salvar config: {e}")


class SheetsReader:
    """Lê dados do Google Sheets"""
    
    @staticmethod
    def extract_spreadsheet_id(url: str) -> Optional[str]:
        """Extrai o ID da planilha da URL"""
        match = re.search(r'/d/([a-zA-Z0-9-_]+)', url)
        return match.group(1) if match else None
    
    @staticmethod
    def get_credentials():
        """Obtém credenciais do Google"""
        creds = None
        token_path = Path('token.json')
        
        if token_path.exists():
            creds = Credentials.from_authorized_user_file('token.json', SCOPES)
        
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                # Usuário precisa fazer login
                return None
        
        if creds:
            with open('token.json', 'w') as token:
                token.write(creds.to_json())
        
        return creds
    
    @staticmethod
    def read_sheet(spreadsheet_url: str, sheet_name: str) -> Optional[pd.DataFrame]:
        """Lê dados da planilha"""
        try:
            creds = SheetsReader.get_credentials()
            if not creds:
                return None
            
            spreadsheet_id = SheetsReader.extract_spreadsheet_id(spreadsheet_url)
            if not spreadsheet_id:
                raise ValueError("URL da planilha inválida")
            
            service = build('sheets', 'v4', credentials=creds)
            sheet = service.spreadsheets()
            
            result = sheet.values().get(
                spreadsheetId=spreadsheet_id,
                range=f"{sheet_name}!A:Z"
            ).execute()
            
            values = result.get('values', [])
            if not values:
                return None
            
            df = pd.DataFrame(values[1:], columns=values[0])
            return df
            
        except Exception as e:
            print(f"Erro ao ler planilha: {e}")
            return None


class TelegramWorker(QThread):
    """Thread para operações do Telegram"""
    
    progress = pyqtSignal(str)
    finished = pyqtSignal(bool, str)
    update_progress_bar = pyqtSignal(int, int)
    
    def __init__(self, config: Dict, clientes_data: List[Dict]):
        super().__init__()
        self.config = config
        self.clientes_data = clientes_data
        self.client = None
        
    def run(self):
        """Executa o envio de mensagens"""
        asyncio.run(self.send_messages())
    
    async def send_messages(self):
        """Envia mensagens para os clientes"""
        try:
            api_id = self.config.get('api_id')
            api_hash = self.config.get('api_hash')
            phone = self.config.get('phone_number')
            
            if not all([api_id, api_hash, phone]):
                self.finished.emit(False, "Configurações do Telegram incompletas")
                return
            
            self.progress.emit("🔄 Conectando ao Telegram...")
            
            self.client = TelegramClient(SESSION_FILE, api_id, api_hash)
            await self.client.connect()
            
            # Verifica se está autorizado
            if not await self.client.is_user_authorized():
                self.progress.emit("📱 Enviando código de verificação...")
                await self.client.send_code_request(phone)
                self.finished.emit(False, "Código enviado! Insira o código no campo apropriado e tente novamente.")
                return
            
            self.progress.emit(f"✅ Conectado! Enviando para {len(self.clientes_data)} clientes...")
            
            total = len(self.clientes_data)
            enviados = 0
            erros = 0
            
            for idx, cliente in enumerate(self.clientes_data, 1):
                try:
                    nome = cliente['nome']
                    username = cliente['username']
                    valor = cliente['valor']
                    resultado_u = cliente['resultado_u']
                    
                    self.progress.emit(f"📤 Enviando para {nome} (@{username})...")
                    
                    # Monta a mensagem
                    mensagem = self.config['mensagem_template'].format(
                        nome=nome,
                        resultado_u=f"{resultado_u:.2f}",
                        valor_reais=f"{valor:.2f}",
                        link_planilha=self.config['spreadsheet_url']
                    )
                    
                    # Envia mensagem
                    try:
                        await self.client.send_message(username, mensagem)
                        enviados += 1
                        self.progress.emit(f"✅ Enviado para {nome}")
                    except FloodWaitError as e:
                        wait_time = e.seconds
                        self.progress.emit(f"⏳ Limite de taxa atingido. Aguardando {wait_time}s...")
                        await asyncio.sleep(wait_time)
                        await self.client.send_message(username, mensagem)
                        enviados += 1
                    except Exception as e:
                        erros += 1
                        self.progress.emit(f"❌ Erro ao enviar para {nome}: {str(e)}")
                    
                    self.update_progress_bar.emit(idx, total)
                    
                    # Pequeno delay entre mensagens
                    await asyncio.sleep(2)
                    
                except Exception as e:
                    erros += 1
                    self.progress.emit(f"❌ Erro ao processar cliente: {str(e)}")
            
            await self.client.disconnect()
            
            resultado = f"✅ Processo concluído!\n\n📊 Resumo:\n✅ Enviados: {enviados}\n❌ Erros: {erros}\n📝 Total: {total}"
            self.progress.emit(resultado)
            self.finished.emit(True, resultado)
            
        except Exception as e:
            self.progress.emit(f"❌ Erro fatal: {str(e)}")
            self.finished.emit(False, f"Erro: {str(e)}")


class MainWindow(QMainWindow):
    """Janela principal da aplicação"""
    
    def __init__(self):
        super().__init__()
        self.config_manager = ConfigManager()
        self.config = self.config_manager.load()
        self.df_clientes = None
        self.worker = None
        
        self.init_ui()
        self.load_config_to_ui()
        
    def init_ui(self):
        """Inicializa a interface"""
        self.setWindowTitle("Sistema de Cobrança Automática - Telegram")
        self.setMinimumSize(900, 700)
        
        # Widget central com tabs
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout(central_widget)
        
        # Título
        title = QLabel("📊 Sistema de Cobrança via Telegram")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        # Tabs
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)
        
        # Tab 1: Configurações do Telegram
        self.tab_telegram = self.create_telegram_tab()
        self.tabs.addTab(self.tab_telegram, "🔐 Telegram")
        
        # Tab 2: Configurações da Planilha
        self.tab_planilha = self.create_planilha_tab()
        self.tabs.addTab(self.tab_planilha, "📋 Planilha")
        
        # Tab 3: Mensagem e Valores
        self.tab_mensagem = self.create_mensagem_tab()
        self.tabs.addTab(self.tab_mensagem, "💬 Mensagem")
        
        # Tab 4: Clientes e Envio
        self.tab_envio = self.create_envio_tab()
        self.tabs.addTab(self.tab_envio, "📤 Enviar")
        
        # Botão salvar configurações
        btn_salvar = QPushButton("💾 Salvar Configurações")
        btn_salvar.clicked.connect(self.save_config)
        btn_salvar.setStyleSheet("QPushButton { background-color: #4CAF50; color: white; padding: 10px; font-weight: bold; }")
        layout.addWidget(btn_salvar)
        
    def create_telegram_tab(self) -> QWidget:
        """Cria a tab de configurações do Telegram"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Instruções
        info_group = QGroupBox("ℹ️ Como obter credenciais do Telegram")
        info_layout = QVBoxLayout(info_group)
        info_text = QLabel(
            "1. Acesse: https://my.telegram.org\n"
            "2. Faça login com seu número\n"
            "3. Vá em 'API Development Tools'\n"
            "4. Crie um app e copie o API ID e API Hash"
        )
        info_text.setWordWrap(True)
        info_layout.addWidget(info_text)
        layout.addWidget(info_group)
        
        # Formulário
        form_group = QGroupBox("🔑 Credenciais")
        form_layout = QFormLayout(form_group)
        
        self.txt_api_id = QLineEdit()
        self.txt_api_id.setPlaceholderText("Ex: 12345678")
        form_layout.addRow("API ID:", self.txt_api_id)
        
        self.txt_api_hash = QLineEdit()
        self.txt_api_hash.setPlaceholderText("Ex: 1a2b3c4d5e6f7g8h9i0j")
        form_layout.addRow("API Hash:", self.txt_api_hash)
        
        self.txt_phone = QLineEdit()
        self.txt_phone.setPlaceholderText("Ex: +5581999999999")
        form_layout.addRow("Telefone:", self.txt_phone)
        
        layout.addWidget(form_group)
        
        # Botão de teste
        btn_test = QPushButton("🔍 Testar Conexão")
        btn_test.clicked.connect(self.test_telegram_connection)
        layout.addWidget(btn_test)
        
        layout.addStretch()
        return widget
    
    def create_planilha_tab(self) -> QWidget:
        """Cria a tab de configurações da planilha"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # URL da planilha
        url_group = QGroupBox("🔗 Planilha do Google Sheets")
        url_layout = QFormLayout(url_group)
        
        self.txt_spreadsheet_url = QLineEdit()
        self.txt_spreadsheet_url.setPlaceholderText("Cole a URL completa da planilha")
        url_layout.addRow("URL:", self.txt_spreadsheet_url)
        
        self.txt_sheet_name = QLineEdit()
        self.txt_sheet_name.setPlaceholderText("Ex: Resultados Clientes")
        url_layout.addRow("Nome da Aba:", self.txt_sheet_name)
        
        layout.addWidget(url_group)
        
        # Configuração de colunas
        cols_group = QGroupBox("📊 Colunas da Planilha")
        cols_layout = QFormLayout(cols_group)
        
        self.txt_col_nome = QLineEdit()
        self.txt_col_nome.setPlaceholderText("Nome da coluna com o nome do cliente")
        cols_layout.addRow("Coluna Nome:", self.txt_col_nome)
        
        self.txt_col_resultado = QLineEdit()
        self.txt_col_resultado.setPlaceholderText("Nome da coluna com o resultado em unidades")
        cols_layout.addRow("Coluna Resultado:", self.txt_col_resultado)
        
        layout.addWidget(cols_group)
        
        # Botão autenticar Google
        btn_google = QPushButton("🔐 Autenticar Google Sheets")
        btn_google.clicked.connect(self.authenticate_google)
        layout.addWidget(btn_google)
        
        # Botão carregar dados
        btn_load = QPushButton("📥 Carregar Dados da Planilha")
        btn_load.clicked.connect(self.load_spreadsheet_data)
        layout.addWidget(btn_load)
        
        layout.addStretch()
        return widget
    
    def create_mensagem_tab(self) -> QWidget:
        """Cria a tab de configuração de mensagem"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Valor da unidade
        valor_group = QGroupBox("💰 Valor da Unidade")
        valor_layout = QFormLayout(valor_group)
        
        self.spin_valor_unidade = QDoubleSpinBox()
        self.spin_valor_unidade.setRange(0.01, 100000.00)
        self.spin_valor_unidade.setDecimals(2)
        self.spin_valor_unidade.setSuffix(" R$")
        self.spin_valor_unidade.setValue(100.00)
        valor_layout.addRow("Valor por Unidade:", self.spin_valor_unidade)
        
        layout.addWidget(valor_group)
        
        # Opções
        options_group = QGroupBox("⚙️ Opções de Envio")
        options_layout = QVBoxLayout(options_group)
        
        self.chk_apenas_positivos = QCheckBox("Enviar apenas para clientes com resultado positivo")
        self.chk_apenas_positivos.setChecked(True)
        options_layout.addWidget(self.chk_apenas_positivos)
        
        layout.addWidget(options_group)
        
        # Template da mensagem
        msg_group = QGroupBox("💬 Modelo da Mensagem")
        msg_layout = QVBoxLayout(msg_group)
        
        info = QLabel(
            "Variáveis disponíveis:\n"
            "{nome} - Nome do cliente\n"
            "{resultado_u} - Resultado em unidades\n"
            "{valor_reais} - Valor em reais\n"
            "{link_planilha} - Link da planilha"
        )
        info.setStyleSheet("QLabel { background-color: #E3F2FD; padding: 10px; border-radius: 5px; }")
        msg_layout.addWidget(info)
        
        self.txt_mensagem = QTextEdit()
        self.txt_mensagem.setMinimumHeight(200)
        msg_layout.addWidget(self.txt_mensagem)
        
        layout.addWidget(msg_group)
        
        layout.addStretch()
        return widget
    
    def create_envio_tab(self) -> QWidget:
        """Cria a tab de envio"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Tabela de clientes
        table_group = QGroupBox("👥 Clientes para Cobrança")
        table_layout = QVBoxLayout(table_group)
        
        btn_refresh = QPushButton("🔄 Atualizar Lista de Clientes")
        btn_refresh.clicked.connect(self.refresh_clients_table)
        table_layout.addWidget(btn_refresh)
        
        self.table_clientes = QTableWidget()
        self.table_clientes.setColumnCount(5)
        self.table_clientes.setHorizontalHeaderLabels([
            "Enviar", "Nome", "Username", "Resultado (u)", "Valor (R$)"
        ])
        self.table_clientes.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        table_layout.addWidget(self.table_clientes)
        
        layout.addWidget(table_group)
        
        # Barra de progresso
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        layout.addWidget(self.progress_bar)
        
        # Log de envio
        log_group = QGroupBox("📝 Log de Envio")
        log_layout = QVBoxLayout(log_group)
        
        self.txt_log = QTextEdit()
        self.txt_log.setReadOnly(True)
        self.txt_log.setMaximumHeight(150)
        log_layout.addWidget(self.txt_log)
        
        layout.addWidget(log_group)
        
        # Botão enviar
        self.btn_enviar = QPushButton("📤 ENVIAR MENSAGENS")
        self.btn_enviar.setStyleSheet(
            "QPushButton { background-color: #2196F3; color: white; padding: 15px; "
            "font-size: 14px; font-weight: bold; }"
        )
        self.btn_enviar.clicked.connect(self.send_messages)
        layout.addWidget(self.btn_enviar)
        
        return widget
    
    def load_config_to_ui(self):
        """Carrega configurações para a interface"""
        self.txt_api_id.setText(str(self.config.get('api_id', '')))
        self.txt_api_hash.setText(self.config.get('api_hash', ''))
        self.txt_phone.setText(self.config.get('phone_number', ''))
        self.txt_spreadsheet_url.setText(self.config.get('spreadsheet_url', ''))
        self.txt_sheet_name.setText(self.config.get('sheet_name', 'Resultados Clientes'))
        self.txt_col_nome.setText(self.config.get('coluna_nome', 'Nome'))
        self.txt_col_resultado.setText(self.config.get('coluna_resultado', 'Resultado'))
        self.spin_valor_unidade.setValue(self.config.get('valor_unidade', 100.0))
        self.txt_mensagem.setPlainText(self.config.get('mensagem_template', ''))
        self.chk_apenas_positivos.setChecked(self.config.get('enviar_apenas_positivos', True))
    
    def save_config(self):
        """Salva configurações da interface"""
        self.config['api_id'] = self.txt_api_id.text().strip()
        self.config['api_hash'] = self.txt_api_hash.text().strip()
        self.config['phone_number'] = self.txt_phone.text().strip()
        self.config['spreadsheet_url'] = self.txt_spreadsheet_url.text().strip()
        self.config['sheet_name'] = self.txt_sheet_name.text().strip()
        self.config['coluna_nome'] = self.txt_col_nome.text().strip()
        self.config['coluna_resultado'] = self.txt_col_resultado.text().strip()
        self.config['valor_unidade'] = self.spin_valor_unidade.value()
        self.config['mensagem_template'] = self.txt_mensagem.toPlainText()
        self.config['enviar_apenas_positivos'] = self.chk_apenas_positivos.isChecked()
        
        self.config_manager.save(self.config)
        
        QMessageBox.information(self, "Sucesso", "✅ Configurações salvas com sucesso!")
    
    def test_telegram_connection(self):
        """Testa a conexão com o Telegram"""
        api_id = self.txt_api_id.text().strip()
        api_hash = self.txt_api_hash.text().strip()
        phone = self.txt_phone.text().strip()
        
        if not all([api_id, api_hash, phone]):
            QMessageBox.warning(self, "Erro", "❌ Preencha todos os campos!")
            return
        
        QMessageBox.information(
            self, 
            "Info", 
            "🔄 Funcionalidade de teste será implementada na próxima versão.\n\n"
            "Por enquanto, as credenciais serão validadas durante o envio das mensagens."
        )
    
    def authenticate_google(self):
        """Autentica com o Google Sheets"""
        try:
            # Remove token antigo
            if Path('token.json').exists():
                os.remove('token.json')
            
            # Verifica se tem credentials.json
            if not Path('credentials.json').exists():
                QMessageBox.warning(
                    self,
                    "Arquivo não encontrado",
                    "❌ Arquivo 'credentials.json' não encontrado!\n\n"
                    "📋 PASSO A PASSO:\n\n"
                    "1. Acesse: https://console.cloud.google.com/\n"
                    "2. Crie um projeto (ou selecione um existente)\n"
                    "3. Menu lateral > 'APIs e Serviços' > 'Biblioteca'\n"
                    "4. Procure 'Google Sheets API' e clique em 'Ativar'\n"
                    "5. Menu lateral > 'APIs e Serviços' > 'Credenciais'\n"
                    "6. '+ Criar Credenciais' > 'ID do cliente OAuth'\n"
                    "7. Tipo: 'Aplicativo para computador'\n"
                    "8. Baixe o arquivo JSON\n"
                    "9. Renomeie para 'credentials.json'\n"
                    "10. Coloque na mesma pasta do programa (main.py)"
                )
                return
            
            # Verifica se o arquivo está válido
            try:
                with open('credentials.json', 'r') as f:
                    import json
                    data = json.load(f)
                    
                    # Valida estrutura básica
                    if 'installed' not in data and 'web' not in data:
                        QMessageBox.critical(
                            self,
                            "Arquivo Inválido",
                            "❌ O arquivo 'credentials.json' não está no formato correto!\n\n"
                            "⚠️ ATENÇÃO:\n"
                            "- Você deve baixar as credenciais do tipo 'OAuth 2.0'\n"
                            "- Tipo: 'Aplicativo para computador' (Desktop app)\n"
                            "- NÃO use credenciais de 'Conta de serviço'\n\n"
                            "Passos corretos:\n"
                            "1. Google Cloud Console > Credenciais\n"
                            "2. '+ Criar Credenciais' > 'ID do cliente OAuth'\n"
                            "3. Tipo: 'Aplicativo para computador'\n"
                            "4. Criar > Baixar JSON\n"
                            "5. Renomear para 'credentials.json'"
                        )
                        return
            except json.JSONDecodeError:
                QMessageBox.critical(
                    self,
                    "Arquivo Corrompido",
                    "❌ O arquivo 'credentials.json' está corrompido ou vazio!\n\n"
                    "Possíveis causas:\n"
                    "• Arquivo não foi baixado completamente\n"
                    "• Arquivo foi editado manualmente\n"
                    "• Download foi interrompido\n\n"
                    "✅ Solução:\n"
                    "1. Delete o arquivo 'credentials.json' atual\n"
                    "2. Baixe novamente do Google Cloud Console\n"
                    "3. Não edite o arquivo manualmente\n"
                    "4. Certifique-se de que o download está completo"
                )
                return
            except Exception as e:
                QMessageBox.critical(
                    self,
                    "Erro ao Ler Arquivo",
                    f"❌ Erro ao ler 'credentials.json': {str(e)}\n\n"
                    "Tente baixar o arquivo novamente do Google Cloud Console."
                )
                return
            
            # Tenta autenticar
            self.txt_log.append("🔄 Iniciando autenticação Google...")
            self.txt_log.append("⏳ Uma janela do navegador abrirá...")
            
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES
            )
            
            try:
                creds = flow.run_local_server(port=0)
            except Exception as auth_error:
                # Erro específico de acesso negado
                if "access_denied" in str(auth_error).lower() or "403" in str(auth_error):
                    self.txt_log.append("❌ Acesso negado pelo Google")
                    QMessageBox.critical(
                        self,
                        "Acesso Bloqueado",
                        "❌ ERRO: App em modo de teste - Acesso negado!\n\n"
                        "📋 SOLUÇÃO (5 minutos):\n\n"
                        "1. Acesse: https://console.cloud.google.com/\n"
                        "2. Menu lateral > 'APIs e Serviços' > 'Tela de consentimento OAuth'\n"
                        "3. Role até a seção 'Usuários de teste'\n"
                        "4. Clique em '+ ADICIONAR USUÁRIOS'\n"
                        "5. Digite seu e-mail: gilberto9@gmail.com\n"
                        "6. Clique em 'Salvar'\n"
                        "7. Aguarde 1-2 minutos\n"
                        "8. Tente autenticar novamente\n\n"
                        "ℹ️ Seu app está em modo de teste, por isso só usuários\n"
                        "autorizados podem acessar. Você precisa se adicionar!"
                    )
                    return
                else:
                    raise auth_error
            
            with open('token.json', 'w') as token:
                token.write(creds.to_json())
            
            self.txt_log.append("✅ Autenticação concluída!")
            QMessageBox.information(
                self, 
                "Sucesso", 
                "✅ Autenticação realizada com sucesso!\n\n"
                "Agora você pode carregar dados da planilha."
            )
            
        except Exception as e:
            error_msg = str(e)
            self.txt_log.append(f"❌ Erro: {error_msg}")
            
            # Mensagens de erro mais específicas
            if "redirect_uri_mismatch" in error_msg.lower():
                QMessageBox.critical(
                    self, 
                    "Erro de Redirecionamento", 
                    "❌ Erro: URI de redirecionamento inválido\n\n"
                    "Configure o redirect URI no Google Cloud Console:\n"
                    "1. Vá em 'Credenciais'\n"
                    "2. Clique no seu OAuth 2.0 Client ID\n"
                    "3. Adicione em 'URIs de redirecionamento autorizados':\n"
                    "   http://localhost:8080/\n"
                    "4. Salve e tente novamente"
                )
            else:
                QMessageBox.critical(
                    self, 
                    "Erro na Autenticação", 
                    f"❌ Erro na autenticação:\n\n{error_msg}\n\n"
                    "Verifique:\n"
                    "• Conexão com internet\n"
                    "• Arquivo credentials.json está correto\n"
                    "• Google Sheets API está ativada"
                )
    
    def load_spreadsheet_data(self):
        """Carrega dados da planilha"""
        try:
            url = self.txt_spreadsheet_url.text().strip()
            sheet_name = self.txt_sheet_name.text().strip()
            
            if not url or not sheet_name:
                QMessageBox.warning(self, "Erro", "❌ Preencha a URL e o nome da aba!")
                return
            
            if not Path('token.json').exists():
                QMessageBox.warning(
                    self, 
                    "Não autenticado", 
                    "❌ Faça a autenticação com o Google Sheets primeiro!"
                )
                return
            
            self.txt_log.append("🔄 Carregando dados da planilha...")
            
            self.df_clientes = SheetsReader.read_sheet(url, sheet_name)
            
            if self.df_clientes is None or self.df_clientes.empty:
                QMessageBox.warning(self, "Erro", "❌ Não foi possível carregar os dados!")
                self.txt_log.append("❌ Erro ao carregar dados")
                return
            
            self.txt_log.append(f"✅ Dados carregados! {len(self.df_clientes)} registros encontrados")
            QMessageBox.information(
                self, 
                "Sucesso", 
                f"✅ Dados carregados com sucesso!\n\n📊 Total de registros: {len(self.df_clientes)}"
            )
            
            # Atualiza tabela
            self.refresh_clients_table()
            
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"❌ Erro ao carregar planilha: {str(e)}")
            self.txt_log.append(f"❌ Erro: {str(e)}")
    
    def refresh_clients_table(self):
        """Atualiza a tabela de clientes"""
        if self.df_clientes is None or self.df_clientes.empty:
            QMessageBox.warning(self, "Aviso", "❌ Carregue os dados da planilha primeiro!")
            return
        
        try:
            col_nome = self.txt_col_nome.text().strip()
            col_resultado = self.txt_col_resultado.text().strip()
            valor_unidade = self.spin_valor_unidade.value()
            apenas_positivos = self.chk_apenas_positivos.isChecked()
            
            # Verifica se as colunas existem
            if col_nome not in self.df_clientes.columns:
                QMessageBox.warning(self, "Erro", f"❌ Coluna '{col_nome}' não encontrada na planilha!")
                return
            
            if col_resultado not in self.df_clientes.columns:
                QMessageBox.warning(self, "Erro", f"❌ Coluna '{col_resultado}' não encontrada na planilha!")
                return
            
            # Filtra dados
            df = self.df_clientes.copy()
            
            # Remove linhas vazias
            df = df[df[col_nome].notna() & (df[col_nome] != '')]
            df = df[df[col_resultado].notna() & (df[col_resultado] != '')]
            
            # Converte resultado para numérico
            df[col_resultado] = pd.to_numeric(df[col_resultado], errors='coerce')
            df = df[df[col_resultado].notna()]
            
            # Filtra apenas positivos se necessário
            if apenas_positivos:
                df = df[df[col_resultado] > 0]
            
            # Limpa tabela
            self.table_clientes.setRowCount(0)
            
            # Preenche tabela
            for idx, row in df.iterrows():
                nome = str(row[col_nome])
                resultado_u = float(row[col_resultado])
                valor_reais = resultado_u * valor_unidade
                
                # Extrai username (assume que está entre parênteses ou é o próprio nome)
                username = nome
                if '(' in nome and ')' in nome:
                    username = nome[nome.find('(')+1:nome.find(')')]
                    if username.startswith('@'):
                        username = username[1:]
                
                row_position = self.table_clientes.rowCount()
                self.table_clientes.insertRow(row_position)
                
                # Checkbox
                chk = QCheckBox()
                chk.setChecked(True)
                self.table_clientes.setCellWidget(row_position, 0, chk)
                
                # Dados
                self.table_clientes.setItem(row_position, 1, QTableWidgetItem(nome))
                self.table_clientes.setItem(row_position, 2, QTableWidgetItem(username))
                self.table_clientes.setItem(row_position, 3, QTableWidgetItem(f"{resultado_u:.2f}"))
                self.table_clientes.setItem(row_position, 4, QTableWidgetItem(f"R$ {valor_reais:.2f}"))
            
            self.txt_log.append(f"✅ Tabela atualizada! {self.table_clientes.rowCount()} clientes")
            
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"❌ Erro ao atualizar tabela: {str(e)}")
            self.txt_log.append(f"❌ Erro: {str(e)}")
    
    def send_messages(self):
        """Envia mensagens para os clientes"""
        if self.table_clientes.rowCount() == 0:
            QMessageBox.warning(self, "Erro", "❌ Nenhum cliente na lista!")
            return
        
        # Salva configurações antes de enviar
        self.save_config()
        
        # Coleta clientes selecionados
        clientes_selecionados = []
        
        for row in range(self.table_clientes.rowCount()):
            chk = self.table_clientes.cellWidget(row, 0)
            if chk and chk.isChecked():
                nome = self.table_clientes.item(row, 1).text()
                username = self.table_clientes.item(row, 2).text()
                resultado_u = float(self.table_clientes.item(row, 3).text())
                valor = float(self.table_clientes.item(row, 4).text().replace('R$ ', '').replace(',', '.'))
                
                clientes_selecionados.append({
                    'nome': nome,
                    'username': username,
                    'resultado_u': resultado_u,
                    'valor': valor
                })
        
        if not clientes_selecionados:
            QMessageBox.warning(self, "Erro", "❌ Selecione pelo menos um cliente!")
            return
        
        # Confirmação
        resposta = QMessageBox.question(
            self,
            "Confirmar Envio",
            f"📤 Deseja enviar mensagens para {len(clientes_selecionados)} clientes?\n\n"
            f"⚠️ As mensagens serão enviadas pela sua conta do Telegram.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if resposta != QMessageBox.StandardButton.Yes:
            return
        
        # Desabilita botão
        self.btn_enviar.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.txt_log.clear()
        
        # Inicia worker
        self.worker = TelegramWorker(self.config, clientes_selecionados)
        self.worker.progress.connect(self.on_progress)
        self.worker.finished.connect(self.on_finished)
        self.worker.update_progress_bar.connect(self.update_progress)
        self.worker.start()
    
    def on_progress(self, message: str):
        """Atualiza o log com progresso"""
        self.txt_log.append(message)
        
        # Auto-scroll
        scrollbar = self.txt_log.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())
    
    def update_progress(self, current: int, total: int):
        """Atualiza barra de progresso"""
        percentage = int((current / total) * 100)
        self.progress_bar.setValue(percentage)
    
    def on_finished(self, success: bool, message: str):
        """Callback quando o envio termina"""
        self.btn_enviar.setEnabled(True)
        self.progress_bar.setVisible(False)
        
        if success:
            QMessageBox.information(self, "Concluído", message)
        else:
            QMessageBox.warning(self, "Atenção", message)
    
    def closeEvent(self, event):
        """Evento ao fechar a janela"""
        # Salva configurações ao fechar
        self.save_config()
        event.accept()


def main():
    """Função principal"""
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
