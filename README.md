# 📊 Sistema de Cobrança Automática via Telegram

Sistema completo para automatizar o envio de mensagens de cobrança personalizadas para clientes do seu grupo de apostas, usando sua própria conta do Telegram.

## 🎯 Funcionalidades

- ✅ Interface gráfica intuitiva e completa
- ✅ Integração com Google Sheets para dados dos clientes
- ✅ Envio automático via sua conta do Telegram (não é bot)
- ✅ Personalização completa da mensagem
- ✅ Configuração do valor por unidade
- ✅ Seleção individual de clientes
- ✅ Filtro para enviar apenas para resultados positivos
- ✅ Log detalhado de envios
- ✅ Configurações salvas automaticamente
- ✅ Barra de progresso e feedback visual

## 📋 Pré-requisitos

### 1. Python 3.8 ou superior
```bash
python --version
```

### 2. Credenciais do Telegram API

Para usar sua conta do Telegram, você precisa criar um app:

1. Acesse: https://my.telegram.org
2. Faça login com seu número de telefone
3. Vá em "API Development Tools"
4. Preencha o formulário:
   - App title: "Sistema Cobrança"
   - Short name: "cobranca"
   - Platform: Desktop
5. Copie o **API ID** e **API Hash**

### 3. Credenciais do Google Sheets API

Para acessar sua planilha no Google Sheets:

**⚠️ IMPORTANTE: Leia o guia completo em `GOOGLE_CREDENTIALS_GUIA.md`**

Resumo rápido:
1. Acesse: https://console.cloud.google.com/
2. Crie um novo projeto (ou selecione um existente)
3. Ative a **Google Sheets API**
4. Configure a **Tela de consentimento OAuth**
5. Crie credenciais **OAuth 2.0**:
   - **TIPO**: "Aplicativo para computador" ⚠️ IMPORTANTE!
   - NÃO use "Conta de serviço"
6. Baixe o arquivo JSON
7. Renomeie para **credentials.json**
8. Coloque na pasta do programa

**Se tiver o erro "Expecting value: line 1 column 1":**
→ Leia o arquivo `GOOGLE_CREDENTIALS_GUIA.md` para solução completa!

## 🚀 Instalação

### Passo 1: Instalar dependências
```bash
cd telegram_cobranca
pip install -r requirements.txt
```

### Passo 2: Configurar credentials.json
Coloque o arquivo `credentials.json` (do Google) na pasta `telegram_cobranca/`.

### Passo 3: Executar o programa
```bash
python main.py
```

## 📖 Como Usar

### Primeira Execução

#### 1. Configurar Telegram (Aba 🔐 Telegram)
- Cole o **API ID** obtido em my.telegram.org
- Cole o **API Hash**
- Digite seu **número de telefone** com código do país (ex: +5581999999999)

#### 2. Configurar Google Sheets (Aba 📋 Planilha)
- Cole a **URL da planilha** do Google Sheets
- Digite o **nome da aba** (ex: "Resultados Clientes")
- Digite o nome da **coluna com o nome** do cliente
- Digite o nome da **coluna com o resultado** (em unidades)
- Clique em "🔐 Autenticar Google Sheets"
  - Uma janela do navegador abrirá
  - Faça login e autorize o acesso
- Clique em "📥 Carregar Dados da Planilha"

#### 3. Configurar Mensagem (Aba 💬 Mensagem)
- Defina o **valor por unidade** em R$
- Marque/desmarque "Enviar apenas para clientes com resultado positivo"
- Personalize a **mensagem** usando as variáveis:
  - `{nome}` - Nome do cliente
  - `{resultado_u}` - Resultado em unidades
  - `{valor_reais}` - Valor em reais
  - `{link_planilha}` - Link da planilha

#### 4. Enviar (Aba 📤 Enviar)
- Clique em "🔄 Atualizar Lista de Clientes"
- Revise a lista de clientes
- Marque/desmarque clientes específicos
- Clique em "📤 ENVIAR MENSAGENS"
- **Na primeira vez**, você receberá um código no Telegram
  - Digite o código quando solicitado
- Confirme o envio

### Uso Regular

Após a configuração inicial, basta:

1. Abrir o programa
2. Ir na aba "📤 Enviar"
3. Clicar em "🔄 Atualizar Lista de Clientes"
4. Revisar e enviar

As configurações ficam salvas entre as execuções!

## 📊 Formato da Planilha

Sua planilha deve ter pelo menos estas colunas:

| Nome | Resultado | ... |
|------|-----------|-----|
| João Silva (@joaosilva) | 2.93 | ... |
| Maria Santos (@mariasantos) | -1.50 | ... |
| Pedro Costa (@pedrocosta) | 5.20 | ... |

**Importante:**
- O **username do Telegram** deve estar entre parênteses no nome
  - Exemplo: "João Silva (@joaosilva)"
  - O programa extrairá automaticamente o @joaosilva
- O **resultado** deve ser numérico (use ponto para decimal)
- Se marcar "apenas positivos", clientes com resultado negativo não aparecerão

## 🔧 Solução de Problemas

### 🔍 Script de Diagnóstico Automático
Execute para verificar se está tudo configurado corretamente:
```bash
python diagnostico.py
```

### "Expecting value: line 1 column 1 (char 0)"
**Problema**: Arquivo credentials.json vazio, corrompido ou tipo errado

**Solução completa**: Leia o arquivo `GOOGLE_CREDENTIALS_GUIA.md`

**Solução rápida**:
1. Delete o credentials.json atual
2. Acesse Google Cloud Console
3. Crie NOVAS credenciais OAuth 2.0
4. **IMPORTANTE**: Tipo "Aplicativo para computador"
5. Baixe o JSON novamente
6. Renomeie para credentials.json
7. Coloque na mesma pasta do main.py

### "Arquivo credentials.json não encontrado"
- Baixe as credenciais do Google Cloud Console
- Renomeie para `credentials.json`
- Coloque na pasta `telegram_cobranca/`

### "Código enviado! Insira o código..."
- Na primeira autenticação, o Telegram enviará um código
- O programa solicitará o código
- Digite o código recebido no Telegram

### "Coluna não encontrada na planilha"
- Verifique se os nomes das colunas estão exatos
- O nome é case-sensitive (maiúsculas/minúsculas importam)
- Exemplo: "Nome" ≠ "nome"

### "Erro ao carregar planilha"
- Verifique se a URL está correta
- Verifique se o nome da aba está correto
- Verifique se fez a autenticação do Google

### Limite de taxa atingido
- O Telegram tem limites de mensagens por segundo
- O programa detecta e aguarda automaticamente
- Não se preocupe, é normal!

## 📁 Estrutura de Arquivos

```
telegram_cobranca/
├── main.py                  # Programa principal
├── requirements.txt         # Dependências
├── credentials.json         # Credenciais Google (você cria)
├── config.json             # Configurações (criado automaticamente)
├── token.json              # Token Google (criado automaticamente)
├── telegram_session.session # Sessão Telegram (criada automaticamente)
└── README.md               # Este arquivo
```

## 🔒 Segurança

- **Nunca compartilhe** seus arquivos `credentials.json`, `token.json` ou `telegram_session.session`
- Estes arquivos contêm credenciais sensíveis
- Mantenha-os seguros e privados

## 💡 Dicas

1. **Teste primeiro**: Envie para você mesmo antes de enviar para todos
2. **Revise a lista**: Sempre revise a tabela antes de enviar
3. **Backup**: Mantenha backup do arquivo `config.json`
4. **Mensagens curtas**: Evite mensagens muito longas
5. **Horário adequado**: Envie em horários apropriados

## 🆘 Suporte

Se encontrar problemas:

1. Verifique se todas as dependências estão instaladas
2. Confira se as credenciais estão corretas
3. Revise os logs na aba "📤 Enviar"
4. Verifique a conexão com a internet

## 📝 Exemplo de Mensagem

```
Olá João Silva! 👋

📊 Resultado do período:
💰 Lucro: 2.93 unidades
💵 Valor a pagar: R$ 293.00

📋 Confira a planilha completa: https://docs.google.com/spreadsheets/d/...

Aguardo seu pagamento. Qualquer dúvida, estou à disposição!
```

## 🔄 Atualizações Futuras

Funcionalidades planejadas:
- [ ] Agendamento de envios
- [ ] Histórico de cobranças
- [ ] Relatórios detalhados
- [ ] Múltiplos templates de mensagem
- [ ] Exportar lista de inadimplentes

## 📜 Licença

Uso pessoal e comercial permitido.

---

**Desenvolvido para facilitar a gestão de cobranças em grupos de apostas no modelo staking.**

⚠️ **Aviso**: Use com responsabilidade. Respeite a privacidade dos seus clientes.
