# ❓ Perguntas Frequentes (FAQ)

## 🔐 Segurança e Privacidade

### "Acesso bloqueado: o app não concluiu o processo de verificação"
**Erro 403: access_denied**

Seu app OAuth está em modo de teste. Você precisa se adicionar como testador!

**Solução rápida:**
1. https://console.cloud.google.com/
2. APIs e Serviços > Tela de consentimento OAuth
3. Usuários de teste > + ADICIONAR USUÁRIOS
4. Digite seu e-mail (gilberto9@gmail.com)
5. Salvar e aguardar 2 minutos
6. Tentar novamente

**Leia o guia completo:** `ERRO_ACESSO_BLOQUEADO.md`

### É seguro usar minha conta do Telegram?
Sim! O programa usa a API oficial do Telegram (Telethon) e funciona como se você estivesse enviando mensagens manualmente. Suas credenciais ficam apenas no seu computador.

### Onde ficam armazenadas minhas credenciais?
Todas as credenciais ficam armazenadas localmente no seu computador:
- `config.json` - Configurações gerais
- `telegram_session.session` - Sessão do Telegram
- `token.json` - Token do Google
- `credentials.json` - Credenciais do Google

**NUNCA compartilhe esses arquivos!**

### O Telegram pode me banir por usar isso?
Não, desde que:
- Você não envie SPAM
- Respeite os limites de mensagens
- Use apenas com seus clientes legítimos
- Não abuse do sistema

O programa já respeita automaticamente os limites do Telegram.

## 📊 Sobre a Planilha

### Preciso compartilhar a planilha com alguém?
Não! Basta você ter acesso à planilha na sua conta Google. O programa acessa usando suas credenciais.

### Posso usar Excel em vez de Google Sheets?
Não diretamente. Mas você pode:
1. Fazer upload do Excel para o Google Drive
2. Abrir com Google Sheets
3. Usar normalmente

### A planilha precisa estar em formato específico?
Sim, precisa ter pelo menos:
- Uma coluna com o **nome** do cliente
- Uma coluna com o **resultado** (número)
- O username do Telegram no formato: `Nome (@username)`

Exemplo:
```
| Nome                    | Resultado |
|-------------------------|-----------|
| João Silva (@joaosilva) | 2.93      |
```

### Posso ter outras colunas na planilha?
Sim! O programa só usa as colunas que você configurar. Pode ter quantas colunas quiser.

### O que acontece se o resultado for negativo?
Se você marcar "Enviar apenas para resultados positivos", clientes com resultado negativo não receberão mensagem. Caso contrário, receberão normalmente.

## 💬 Sobre as Mensagens

### Posso personalizar a mensagem?
Sim! Totalmente. Use as variáveis:
- `{nome}` - Nome do cliente
- `{resultado_u}` - Resultado em unidades
- `{valor_reais}` - Valor em reais
- `{link_planilha}` - Link da planilha

### Posso usar emojis?
Sim! Use à vontade. 😀

### Posso adicionar imagens?
Atualmente não. A versão atual envia apenas texto.

### Posso ter múltiplos templates?
Não na versão atual. Mas você pode copiar e colar diferentes mensagens quando necessário.

## 🔧 Problemas Técnicos

### "ModuleNotFoundError: No module named..."
Execute novamente:
```bash
pip install -r requirements.txt
```

### "credentials.json not found"
Você precisa baixar o arquivo do Google Cloud Console:
1. https://console.cloud.google.com/
2. Crie credenciais OAuth 2.0
3. Baixe o arquivo
4. Renomeie para `credentials.json`
5. Coloque na pasta do programa

### "Código enviado! Insira o código..."
Na primeira vez que conectar ao Telegram:
1. Você receberá um código via Telegram
2. O programa pedirá o código
3. Digite o código
4. Pronto! Na próxima vez não precisará

### "FloodWaitError"
Isso significa que você atingiu o limite de mensagens do Telegram. O programa aguardará automaticamente e continuará. É normal!

### "Coluna 'Nome' não encontrada"
Verifique:
- O nome da coluna está exato? (maiúsculas/minúsculas)
- A aba está correta?
- Você carregou os dados?

### Programa trava ao clicar "Enviar"
Verifique:
- Conexão com internet
- Credenciais do Telegram corretas
- Sessão do Telegram válida

Se persistir, delete o arquivo `telegram_session.session` e tente novamente.

## 💰 Sobre Valores e Cálculos

### Como funciona o cálculo?
```
Valor a Pagar = Resultado (unidades) × Valor por Unidade
```

Exemplo:
- Resultado: 2.93 unidades
- Valor/unidade: R$ 100
- Valor a pagar: R$ 293,00

### Posso mudar o valor da unidade depois?
Sim! Basta alterar na aba "💬 Mensagem" e salvar.

### O programa arredonda valores?
Sim, para 2 casas decimais (centavos).

## 📤 Sobre o Envio

### Quantas mensagens posso enviar por vez?
Não há limite fixo no programa, mas o Telegram tem limites próprios. Se atingir o limite, o programa aguarda automaticamente.

### Posso cancelar o envio no meio?
Não na versão atual. Por isso, sempre revise bem antes de enviar!

### Posso enviar para grupos?
Não, apenas mensagens privadas (DM).

### E se um cliente não tiver username?
O programa não conseguirá enviar. Todos os clientes precisam de um username configurado no Telegram.

### Posso agendar envios?
Não na versão atual.

## 🔄 Atualizações e Manutenção

### Como atualizo o programa?
Baixe a nova versão e substitua apenas o arquivo `main.py`. Seus arquivos de configuração serão mantidos.

### Posso usar em múltiplos computadores?
Sim, mas você precisará configurar em cada um. As sessões são independentes.

### Como faço backup?
Copie os arquivos:
- `config.json`
- `telegram_session.session`
- `token.json`

## 🎯 Uso Avançado

### Posso modificar o código?
Sim! O código é aberto. Sinta-se livre para modificar.

### Posso adicionar mais funcionalidades?
Sim! O código está bem documentado para facilitar modificações.

### Tem API para integrar com outros sistemas?
Não na versão atual, mas pode ser desenvolvido.

## 💡 Dicas de Uso

### Melhor horário para enviar?
- Evite madrugada
- Prefira horário comercial
- Evite domingos/feriados

### Como organizar melhor?
1. Mantenha a planilha sempre atualizada
2. Use filtros para separar pendentes/pagos
3. Adicione uma coluna de "Status" na planilha
4. Faça backups regulares

### Como evitar problemas?
1. Sempre teste enviando para você primeiro
2. Revise a lista antes de enviar
3. Verifique os valores calculados
4. Mantenha backups das configurações

## 📞 Suporte

### Onde reportar bugs?
Anote os detalhes do erro e a mensagem no log. Entre em contato com o desenvolvedor.

### Tem vídeo tutorial?
Não ainda, mas a interface é bem intuitiva!

### Posso sugerir melhorias?
Sim! Toda sugestão é bem-vinda.

---

**Não encontrou sua dúvida?** Consulte o README.md completo ou entre em contato.
