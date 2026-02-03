# 🚀 Guia Rápido de Início

## ⚡ Instalação em 3 Passos

### 1️⃣ Instalar Dependências
```bash
# Linux/Mac
./install.sh

# Windows
pip install -r requirements.txt
```

### 2️⃣ Obter Credenciais

#### Telegram API (obrigatório)
1. Acesse: https://my.telegram.org
2. Login > "API Development Tools"
3. Crie um app
4. Copie **API ID** e **API Hash**

#### Google Sheets API (obrigatório)
1. Acesse: https://console.cloud.google.com/
2. Crie projeto > Ative "Google Sheets API"
3. Crie credenciais OAuth 2.0 (Aplicativo Desktop)
4. Baixe como **credentials.json**
5. Coloque na pasta do programa

### 3️⃣ Executar
```bash
python3 main.py
```

## 📝 Configuração Inicial (Primeira Vez)

### Aba 1: 🔐 Telegram
- [ ] Cole o API ID
- [ ] Cole o API Hash
- [ ] Digite seu telefone (+5581999999999)

### Aba 2: 📋 Planilha
- [ ] Cole a URL da planilha
- [ ] Digite o nome da aba
- [ ] Digite o nome da coluna "Nome"
- [ ] Digite o nome da coluna "Resultado"
- [ ] Clique "Autenticar Google Sheets"
- [ ] Clique "Carregar Dados"

### Aba 3: 💬 Mensagem
- [ ] Configure o valor por unidade (R$)
- [ ] Personalize a mensagem
- [ ] Marque "apenas positivos" se necessário

### Aba 4: 📤 Enviar
- [ ] Clique "Atualizar Lista"
- [ ] Revise os clientes
- [ ] Clique "ENVIAR MENSAGENS"

## 💾 Salvar Configurações
Clique em **"💾 Salvar Configurações"** sempre que mudar algo!

## ⚠️ Importante

### Formato do Nome na Planilha
```
João Silva (@joaosilva)
Maria Santos (@mariasantos)
```
O username do Telegram deve estar entre parênteses com @.

### Primeira Autenticação
Na primeira vez, você receberá um **código no Telegram**.
Digite o código quando solicitado.

### Valores na Planilha
Use ponto para decimal: `2.93` (não `2,93`)

## 🎯 Uso Diário

Depois da configuração inicial, o processo é simples:

1. Abrir programa
2. Aba "📤 Enviar"
3. "🔄 Atualizar Lista"
4. Revisar clientes
5. "📤 ENVIAR MENSAGENS"

Pronto! ✅

## 🆘 Problemas Comuns

| Problema | Solução |
|----------|---------|
| "credentials.json não encontrado" | Baixe do Google Cloud Console |
| "Código enviado" | Digite o código recebido no Telegram |
| "Coluna não encontrada" | Verifique o nome exato da coluna |
| "Erro ao carregar planilha" | Verifique URL e autenticação |

## 📞 Contato

Dúvidas? Revise o **README.md** completo para mais detalhes!

---

**Boa cobrança! 💰**
