# 🚫 ERRO: Acesso Bloqueado - App não verificado

## 🎯 Erro que você está vendo:

```
Acesso bloqueado: o app Cobranca não concluiu 
o processo de verificação do Google
```

**Erro 403: access_denied**

## ✅ SOLUÇÃO RÁPIDA (5 minutos)

### Por que acontece?
Seu app OAuth está em **modo de teste**. Apenas usuários autorizados (testadores) podem usar. Você precisa se adicionar como testador!

### Passo a Passo:

#### 1️⃣ Acesse o Google Cloud Console
- URL: https://console.cloud.google.com/
- Faça login com: **gilberto9@gmail.com**

#### 2️⃣ Vá na Tela de Consentimento OAuth
- Menu lateral (☰) > **APIs e Serviços** > **Tela de consentimento OAuth**

#### 3️⃣ Role até "Usuários de teste"
- Na página, role para baixo
- Procure a seção **"Usuários de teste"**

#### 4️⃣ Adicione seu e-mail
- Clique no botão **"+ ADICIONAR USUÁRIOS"**
- Digite: **gilberto9@gmail.com**
- Pressione Enter
- Clique em **"SALVAR"**

#### 5️⃣ Aguarde 1-2 minutos
- O Google precisa processar a alteração
- Tome um café ☕

#### 6️⃣ Tente novamente
- Volte ao programa
- Clique em **"🔐 Autenticar Google Sheets"** novamente
- Agora deve funcionar! ✅

---

## 📸 Passo a Passo Visual

### Tela que você verá:

```
┌─────────────────────────────────────────┐
│  Tela de consentimento OAuth            │
├─────────────────────────────────────────┤
│                                         │
│  Status de publicação: Em produção      │
│                                         │
│  Informações do app                     │
│  Nome do app: Cobranca                  │
│  ...                                    │
│                                         │
│  ┌────────────────────────────────┐    │
│  │ Usuários de teste               │    │
│  │                                 │    │
│  │ [+ ADICIONAR USUÁRIOS]          │ ←── CLIQUE AQUI
│  │                                 │    │
│  │ Lista de usuários:              │    │
│  │ (vazia)                         │    │
│  └────────────────────────────────┘    │
└─────────────────────────────────────────┘
```

### Depois de adicionar:

```
┌─────────────────────────────────────────┐
│  Usuários de teste                      │
│                                         │
│  [+ ADICIONAR USUÁRIOS]                 │
│                                         │
│  Lista de usuários:                     │
│  ✓ gilberto9@gmail.com                 │ ←── ADICIONADO!
└─────────────────────────────────────────┘
```

---

## 🔄 Alternativa: Publicar o App

Se você não quer adicionar testadores toda vez:

### Opção 1: Modo Produção (Recomendado para uso pessoal)
1. Na Tela de consentimento OAuth
2. Clique em **"PUBLICAR APP"**
3. Confirme
4. ⚠️ Mesmo em produção, se for só você usando, funciona normalmente

### Opção 2: Manter em Teste (Atual)
- Adicione até 100 testadores
- Ideal se várias pessoas vão usar o sistema

---

## ❓ Perguntas Frequentes

### Por que preciso fazer isso?
O Google protege os usuários exigindo que apps OAuth sejam verificados ou adicionem testadores explicitamente. Como seu app é novo, está em modo teste.

### É seguro adicionar meu e-mail?
Sim! Você está adicionando seu próprio e-mail ao seu próprio app. É totalmente seguro.

### Preciso fazer isso toda vez?
Não! Uma vez adicionado, você não precisa fazer de novo. A configuração persiste.

### Quantos testadores posso adicionar?
Até 100 usuários de teste.

### E se eu quiser que outros usem?
Adicione o e-mail deles também como testadores, OU publique o app.

### O app vai pedir verificação do Google?
Não para uso pessoal. Se você publicar e muitos usuários usarem, o Google pode pedir verificação formal.

---

## 🔍 Checklist de Verificação

Antes de tentar autenticar novamente:

- [ ] Acessei https://console.cloud.google.com/
- [ ] Fui em "APIs e Serviços" > "Tela de consentimento OAuth"
- [ ] Encontrei a seção "Usuários de teste"
- [ ] Cliquei em "+ ADICIONAR USUÁRIOS"
- [ ] Adicionei: gilberto9@gmail.com
- [ ] Cliquei em "Salvar"
- [ ] Aguardei 1-2 minutos
- [ ] Vou tentar autenticar de novo

---

## 🎬 Resumo Ultra-Rápido

```bash
1. https://console.cloud.google.com/
2. APIs e Serviços > Tela de consentimento OAuth
3. Usuários de teste > + ADICIONAR USUÁRIOS
4. Digite: gilberto9@gmail.com
5. Salvar
6. Aguardar 2 minutos
7. Tentar novamente ✅
```

---

## 💡 Dica Extra

Se mesmo assim não funcionar:

1. **Feche completamente** o navegador
2. **Abra em modo anônimo**
3. Tente autenticar novamente
4. Isso força o Google a recarregar as permissões

---

**Após seguir estes passos, seu erro será resolvido!** ✅

Se tiver dúvidas, veja também: `GOOGLE_CREDENTIALS_GUIA.md`
