#!/usr/bin/env python3
"""
Script de Diagnóstico - Sistema de Cobrança via Telegram
Verifica se todos os arquivos e configurações estão corretos
"""

import os
import json
from pathlib import Path

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def check_file(filename, required=True):
    """Verifica se um arquivo existe e está válido"""
    exists = Path(filename).exists()
    
    if exists:
        size = Path(filename).stat().st_size
        print(f"✅ {filename} - Encontrado ({size} bytes)")
        return True, size
    else:
        if required:
            print(f"❌ {filename} - NÃO ENCONTRADO (OBRIGATÓRIO)")
        else:
            print(f"⚠️  {filename} - Não encontrado (será criado automaticamente)")
        return False, 0

def validate_credentials_json():
    """Valida o arquivo credentials.json"""
    print_header("Validando credentials.json")
    
    if not Path('credentials.json').exists():
        print("❌ Arquivo credentials.json não encontrado!")
        print("\n📋 COMO CRIAR:")
        print("1. Acesse: https://console.cloud.google.com/")
        print("2. Crie credenciais OAuth 2.0")
        print("3. Tipo: 'Aplicativo para computador'")
        print("4. Baixe o JSON e renomeie para 'credentials.json'")
        print("5. Coloque na mesma pasta deste script")
        return False
    
    try:
        with open('credentials.json', 'r') as f:
            data = json.load(f)
        
        # Verifica estrutura
        if 'installed' in data:
            print("✅ Formato correto: OAuth 2.0 Desktop App")
            
            # Verifica campos importantes
            required_fields = ['client_id', 'client_secret', 'auth_uri', 'token_uri']
            missing = []
            
            for field in required_fields:
                if field in data['installed']:
                    print(f"   ✓ {field}: OK")
                else:
                    missing.append(field)
                    print(f"   ✗ {field}: FALTANDO")
            
            if missing:
                print(f"\n⚠️  Campos faltando: {', '.join(missing)}")
                return False
            
            print("\n✅ credentials.json está VÁLIDO!")
            print("\n⚠️  LEMBRE-SE:")
            print("   Se tiver erro 403 'Acesso Bloqueado' ao autenticar:")
            print("   1. Vá em: console.cloud.google.com")
            print("   2. Tela de consentimento OAuth > Usuários de teste")
            print("   3. Adicione seu e-mail como testador")
            print("   4. Leia: ERRO_ACESSO_BLOQUEADO.md para detalhes")
            return True
            
        elif 'web' in data:
            print("⚠️  Formato: OAuth 2.0 Web App")
            print("❌ TIPO INCORRETO! Deve ser 'Aplicativo para computador'")
            print("\n📋 SOLUÇÃO:")
            print("1. Delete as credenciais no Google Cloud Console")
            print("2. Crie novas do tipo 'Aplicativo para computador'")
            print("3. Baixe novamente")
            return False
            
        else:
            print("❌ Formato desconhecido ou inválido")
            print("\n📋 SOLUÇÃO:")
            print("Baixe novamente as credenciais OAuth 2.0")
            print("Tipo: 'Aplicativo para computador'")
            return False
            
    except json.JSONDecodeError as e:
        print(f"❌ Arquivo JSON inválido ou corrompido!")
        print(f"   Erro: {str(e)}")
        print("\n📋 SOLUÇÃO:")
        print("1. Delete o arquivo credentials.json atual")
        print("2. Baixe novamente do Google Cloud Console")
        print("3. NÃO edite o arquivo manualmente")
        return False
        
    except Exception as e:
        print(f"❌ Erro ao ler arquivo: {str(e)}")
        return False

def validate_config_json():
    """Valida o arquivo config.json"""
    print_header("Validando config.json")
    
    if not Path('config.json').exists():
        print("⚠️  config.json não encontrado (será criado na primeira execução)")
        return True
    
    try:
        with open('config.json', 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        print("✅ config.json encontrado e válido")
        
        # Verifica campos importantes
        if config.get('api_id'):
            print(f"   ✓ API ID: Configurado")
        else:
            print(f"   ⚠️  API ID: Não configurado")
        
        if config.get('api_hash'):
            print(f"   ✓ API Hash: Configurado")
        else:
            print(f"   ⚠️  API Hash: Não configurado")
        
        if config.get('phone_number'):
            print(f"   ✓ Telefone: {config['phone_number']}")
        else:
            print(f"   ⚠️  Telefone: Não configurado")
        
        if config.get('spreadsheet_url'):
            print(f"   ✓ URL Planilha: Configurado")
        else:
            print(f"   ⚠️  URL Planilha: Não configurado")
        
        return True
        
    except json.JSONDecodeError:
        print("❌ config.json está corrompido!")
        print("   Solução: Delete o arquivo e deixe o programa criar um novo")
        return False
    except Exception as e:
        print(f"❌ Erro: {str(e)}")
        return False

def check_python_packages():
    """Verifica se os pacotes Python estão instalados"""
    print_header("Verificando Pacotes Python")
    
    required_packages = {
        'telethon': 'Telethon',
        'google.oauth2': 'Google Auth',
        'googleapiclient': 'Google API Client',
        'PyQt6': 'PyQt6',
        'pandas': 'Pandas'
    }
    
    all_installed = True
    
    for package, name in required_packages.items():
        try:
            __import__(package)
            print(f"✅ {name} - Instalado")
        except ImportError:
            print(f"❌ {name} - NÃO INSTALADO")
            all_installed = False
    
    if not all_installed:
        print("\n📋 INSTALAR PACOTES FALTANTES:")
        print("pip install -r requirements.txt")
    
    return all_installed

def main():
    """Função principal de diagnóstico"""
    print("\n" + "🔍"*30)
    print("  DIAGNÓSTICO - SISTEMA DE COBRANÇA VIA TELEGRAM")
    print("🔍"*30)
    
    # Verifica diretório atual
    print(f"\n📁 Diretório atual: {os.getcwd()}")
    
    # 1. Verifica arquivos essenciais
    print_header("Verificando Arquivos")
    
    files_status = {}
    files_status['main.py'] = check_file('main.py', required=True)
    files_status['requirements.txt'] = check_file('requirements.txt', required=True)
    files_status['credentials.json'] = check_file('credentials.json', required=True)
    files_status['config.json'] = check_file('config.json', required=False)
    files_status['token.json'] = check_file('token.json', required=False)
    files_status['telegram_session.session'] = check_file('telegram_session.session', required=False)
    
    # 2. Valida credentials.json
    credentials_valid = False
    if files_status['credentials.json'][0]:
        credentials_valid = validate_credentials_json()
    
    # 3. Valida config.json
    config_valid = True
    if files_status['config.json'][0]:
        config_valid = validate_config_json()
    
    # 4. Verifica pacotes Python
    packages_ok = check_python_packages()
    
    # Resumo final
    print_header("RESUMO DO DIAGNÓSTICO")
    
    issues = []
    
    if not files_status['main.py'][0]:
        issues.append("❌ Arquivo main.py não encontrado")
    
    if not files_status['requirements.txt'][0]:
        issues.append("❌ Arquivo requirements.txt não encontrado")
    
    if not files_status['credentials.json'][0]:
        issues.append("❌ Arquivo credentials.json não encontrado")
    elif not credentials_valid:
        issues.append("❌ Arquivo credentials.json inválido")
    
    if not packages_ok:
        issues.append("❌ Pacotes Python faltando")
    
    if not issues:
        print("\n🎉 TUDO OK! Sistema pronto para uso!")
        print("\n📋 PRÓXIMOS PASSOS:")
        print("1. Execute: python main.py")
        print("2. Configure suas credenciais do Telegram")
        print("3. Faça a autenticação do Google Sheets")
        print("4. Configure sua planilha")
        print("5. Comece a enviar cobranças!")
    else:
        print("\n⚠️  PROBLEMAS ENCONTRADOS:")
        for issue in issues:
            print(f"   {issue}")
        
        print("\n📋 AÇÕES NECESSÁRIAS:")
        
        if not files_status['credentials.json'][0] or not credentials_valid:
            print("\n🔐 CREDENTIALS.JSON:")
            print("   Leia o arquivo: GOOGLE_CREDENTIALS_GUIA.md")
            print("   Ele tem o passo a passo completo!")
        
        if not packages_ok:
            print("\n📦 PACOTES PYTHON:")
            print("   Execute: pip install -r requirements.txt")
    
    print("\n" + "="*60)
    print("  Diagnóstico concluído!")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
