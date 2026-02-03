# 🔐 Como Obter o credentials.json - Guia Completo

## ⚠️ ERRO COMUM: "Expecting value: line 1 column 1 (char 0)"

Este erro acontece quando:
- ❌ O arquivo credentials.json está vazio
- ❌ O arquivo foi baixado incorretamente
- ❌ Você baixou o tipo errado de credencial
- ❌ O arquivo foi editado manualmente

## ✅ SOLUÇÃO: Passo a Passo Correto

### Passo 1: Acessar Google Cloud Console
1. Abra: https://console.cloud.google.com/
2. Faça login com sua conta Google
3. Se for a primeira vez, aceite os termos

### Passo 2: Criar ou Selecionar Projeto
1. No topo da página, clique no seletor de projeto
2. Clique em "**NOVO PROJETO**"
3. Nome do projeto: `Sistema Cobranca` (ou qualquer nome)
4. Clique em "**Criar**"
5. Aguarde alguns segundos até o projeto ser criado
6. Selecione o projeto criado

### Passo 3: Ativar Google Sheets API
1. No menu lateral esquerdo (☰), vá em:
   ```
   APIs e Serviços > Biblioteca
   ```
2. Na barra de pesquisa, digite: `Google Sheets API`
3. Clique em "**Google Sheets API**"
4. Clique no botão azul "**ATIVAR**"
5. Aguarde a ativação (pode levar alguns segundos)

### Passo 4: Configurar Tela de Consentimento OAuth
1. Menu lateral: `APIs e Serviços > Tela de consentimento OAuth`
2. Selecione "**Externo**"
3. Clique em "**Criar**"
4. Preencha apenas os campos obrigatórios:
   - **Nome do app**: Sistema Cobranca
   - **E-mail de suporte do usuário**: seu-email@gmail.com
   - **E-mail do desenvolvedor**: seu-email@gmail.com
5. Clique em "**Salvar e continuar**"
6. Em "Escopos": Clique em "**Salvar e continuar**" (não precisa adicionar nada)
7. Em "Usuários de teste": Clique em "**Salvar e continuar**"
8. Revise e clique em "**Voltar para o painel**"

### Passo 5: Criar Credenciais OAuth 2.0 ⚠️ IMPORTANTE!
1. Menu lateral: `APIs e Serviços > Credenciais`
2. No topo, clique em "**+ CRIAR CREDENCIAIS**"
3. Selecione: "**ID do cliente OAuth**"

   **⚠️ ATENÇÃO - ESCOLHA CORRETA:**
   
4. **Tipo de aplicativo**: Selecione **"Aplicativo para computador"**
   
   ✅ **CORRETO**: Aplicativo para computador (Desktop app)
   ❌ **ERRADO**: Aplicativo da Web, Android, iOS, etc.
   ❌ **ERRADO**: Conta de serviço

5. **Nome**: Digite `Sistema Cobranca Desktop`
6. Clique em "**CRIAR**"

### Passo 6: Baixar o Arquivo JSON ⚠️ CRÍTICO!
1. Uma janela aparecerá com "Cliente OAuth criado"
2. Clique no botão "**FAZER DOWNLOAD DO JSON**"
3. O arquivo será baixado com um nome tipo:
   ```
   client_secret_123456789-abc.apps.googleusercontent.com.json
   ```

### Passo 7: Renomear e Mover o Arquivo
1. Localize o arquivo baixado (geralmente na pasta Downloads)
2. **RENOMEIE** para exatamente: `credentials.json`
3. **MOVA** para a pasta onde está o arquivo `main.py`

**Estrutura correta:**
```
telegram_cobranca/
├── main.py
├── credentials.json  ← AQUI!
├── requirements.txt
└── ...
```

### Passo 8: Verificar o Arquivo
Abra o `credentials.json` em um editor de texto. Ele deve começar assim:

```json
{
  "installed": {
    "client_id": "123456789-abcdefg.apps.googleusercontent.com",
    "project_id": "seu-projeto-123456",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    ...
  }
}
```

✅ **CORRETO**: Começa com `{"installed":`
❌ **ERRADO**: Arquivo vazio ou com outro formato

## 🔍 Verificação de Problemas

### Problema 1: Arquivo Vazio ou Corrompido
**Sintoma**: Erro "Expecting value: line 1 column 1"

**Solução**:
1. Delete o arquivo `credentials.json` atual
2. Volte ao Google Cloud Console
3. Vá em "Credenciais"
4. Na lista de "IDs do cliente OAuth 2.0", clique no ícone de download (⬇️)
5. Baixe novamente
6. Renomeie e mova para a pasta correta

### Problema 2: Tipo Errado de Credencial
**Sintoma**: Erro "não está no formato correto"

**Solução**:
1. Você pode ter baixado credenciais de "Conta de serviço"
2. Delete as credenciais erradas no Google Cloud Console
3. Crie novas credenciais seguindo o Passo 5 corretamente
4. **CERTIFIQUE-SE** de escolher "Aplicativo para computador"

### Problema 3: Arquivo Editado
**Sintoma**: Erro de JSON inválido

**Solução**:
1. **NUNCA** edite o arquivo `credentials.json` manualmente
2. Baixe novamente do Google Cloud Console
3. Não abra em editores que possam modificar o arquivo

### Problema 4: Caminho Errado
**Sintoma**: "Arquivo não encontrado"

**Solução**:
O `credentials.json` DEVE estar na MESMA pasta que o `main.py`:
```
telegram_cobranca/
├── main.py              ← programa
├── credentials.json     ← AQUI, junto!
```

Não coloque em:
- ❌ Pasta de downloads
- ❌ Área de trabalho
- ❌ Outras pastas

## 🎯 Checklist Final

Antes de tentar autenticar novamente:

- [ ] Projeto criado no Google Cloud Console
- [ ] Google Sheets API ativada
- [ ] Tela de consentimento OAuth configurada
- [ ] Credenciais OAuth 2.0 criadas
- [ ] Tipo: "Aplicativo para computador" ✓
- [ ] Arquivo JSON baixado
- [ ] Arquivo renomeado para `credentials.json`
- [ ] Arquivo na mesma pasta que `main.py`
- [ ] Arquivo não foi editado manualmente
- [ ] Arquivo começa com `{"installed":`

## 🔄 Testando

Depois de corrigir:

1. Abra o programa: `python main.py`
2. Vá na aba "📋 Planilha"
3. Clique em "🔐 Autenticar Google Sheets"
4. Uma janela do navegador abrirá
5. Faça login com sua conta Google
6. Clique em "Permitir"
7. Você verá "✅ Autenticação realizada com sucesso!"

## 📞 Ainda com Problemas?

Se mesmo seguindo todos os passos você tiver erros:

1. **Delete completamente**:
   - credentials.json
   - token.json (se existir)

2. **Recomeçe do Passo 5**:
   - Crie NOVAS credenciais
   - Baixe NOVO arquivo JSON
   - Renomeie corretamente

3. **Verifique**:
   - Conexão com internet
   - Não está bloqueado por firewall
   - Está usando a conta Google certa

## 💡 Dica Extra

Se você tem múltiplas contas Google:
- Use o navegador em modo anônimo para autenticar
- Isso evita confusão entre contas
- Escolha a conta correta quando solicitado

---

**Seguindo este guia passo a passo, você não terá mais o erro!** ✅
