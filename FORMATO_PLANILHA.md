# 📋 Formato da Planilha - Guia Completo

## 📊 Estrutura Básica Necessária

Sua planilha precisa ter **no mínimo** estas colunas:

| Nome | Resultado |
|------|-----------|
| João Silva (@joaosilva) | 2.93 |
| Maria Santos (@mariasantos) | -1.50 |
| Pedro Costa (@pedrocosta) | 5.20 |

## ✅ Regras Importantes

### 1. Coluna "Nome"
- **Obrigatório**: Username do Telegram entre parênteses
- **Formato correto**: `Nome Completo (@username)`
- **Exemplos válidos**:
  - `João Silva (@joaosilva)`
  - `Maria (@maria123)`
  - `Pedro Costa Jr (@pedrojr)`
  
- **❌ Formatos INVÁLIDOS**:
  - `João Silva` (sem username)
  - `João Silva joaosilva` (sem @ e parênteses)
  - `João Silva (@)` (username vazio)

### 2. Coluna "Resultado"
- **Tipo**: Número (com ponto decimal)
- **Exemplos válidos**:
  - `2.93`
  - `-1.50`
  - `0.75`
  - `10`
  
- **❌ Formatos INVÁLIDOS**:
  - `2,93` (vírgula em vez de ponto)
  - `R$ 293` (texto/moeda)
  - `2.93u` (com unidade)
  - Vazio ou texto

## 📝 Exemplo Completo de Planilha

Você pode ter quantas colunas quiser! O programa só usa as que você configurar.

| Nome | Email | Telefone | Resultado | Status | Observações |
|------|-------|----------|-----------|--------|-------------|
| João Silva (@joaosilva) | joao@email.com | 81999999999 | 2.93 | Ativo | Cliente VIP |
| Maria Santos (@mariasantos) | maria@email.com | 81988888888 | -1.50 | Ativo | - |
| Pedro Costa (@pedrocosta) | pedro@email.com | 81977777777 | 5.20 | Ativo | - |
| Ana Lima (@analima) | ana@email.com | 81966666666 | 0.00 | Inativo | Pausado |

**O programa só lerá**: Nome e Resultado (conforme você configurar)

## 🔍 Como Obter o Username do Cliente

1. Abra o Telegram
2. Procure o contato do cliente
3. Toque/clique no nome dele
4. Procure o campo **"@username"**
5. Copie o username (sem o @)
6. Na planilha, adicione: `Nome Cliente (@username)`

### ⚠️ E se o cliente não tiver username?

O cliente precisa criar um username no Telegram:
1. Telegram > Configurações > Editar Perfil
2. Username > Criar username
3. Escolher um username único
4. Salvar

**Sem username, o programa NÃO conseguirá enviar mensagens!**

## 📊 Diferentes Formatos Aceitos

### Formato Padrão (Recomendado)
```
| Nome                    | Resultado |
|-------------------------|-----------|
| João Silva (@joaosilva) | 2.93      |
```

### Com Colunas Extras (OK!)
```
| ID | Nome                    | CPF | Resultado | Data      |
|----|-------------------------|-----|-----------|-----------|
| 1  | João Silva (@joaosilva) | ... | 2.93      | 01/02/26  |
```

### Ordem Diferente (OK!)
```
| Resultado | Status | Nome                    |
|-----------|--------|-------------------------|
| 2.93      | Ativo  | João Silva (@joaosilva) |
```

### Nomes de Colunas Personalizados (OK!)
Você pode usar qualquer nome de coluna, basta configurar no programa:

```
| Cliente               | Lucro_Unidades |
|-----------------------|----------------|
| João Silva (@joaosilva) | 2.93          |
```

No programa:
- Coluna Nome: `Cliente`
- Coluna Resultado: `Lucro_Unidades`

## 🚫 Formatos NÃO Suportados

### ❌ Username Fora dos Parênteses
```
| Nome         | Username   | Resultado |
|--------------|------------|-----------|
| João Silva   | @joaosilva | 2.93      |
```
**Problema**: Username em coluna separada

**Solução**: Junte em uma coluna: `João Silva (@joaosilva)`

### ❌ Valores com Vírgula
```
| Nome                    | Resultado |
|-------------------------|-----------|
| João Silva (@joaosilva) | 2,93      |
```
**Problema**: Vírgula em vez de ponto

**Solução**: Use ponto: `2.93`

### ❌ Valores com Texto
```
| Nome                    | Resultado  |
|-------------------------|------------|
| João Silva (@joaosilva) | R$ 293,00  |
```
**Problema**: Valor já em reais com texto

**Solução**: Use apenas o número de unidades: `2.93`

## 💡 Dicas de Organização

### 1. Use Abas Separadas
```
📋 Planilha Principal
  ├── Aba: Resultados Clientes (dados atuais)
  ├── Aba: Histórico Janeiro
  ├── Aba: Histórico Fevereiro
  └── Aba: Configurações
```

### 2. Adicione Coluna de Status
```
| Nome                    | Resultado | Status     |
|-------------------------|-----------|------------|
| João Silva (@joaosilva) | 2.93      | Pago       |
| Maria Santos (@maria)   | 1.50      | Pendente   |
```

### 3. Use Formatação Condicional
- Verde para resultados positivos
- Vermelho para negativos
- Amarelo para pendentes

### 4. Mantenha Backup
- Arquivo > Fazer cópia
- Mantenha versões mensais

## 🔧 Validação da Planilha

Antes de usar no programa, verifique:

- [ ] Todos os clientes têm username no formato `(@username)`
- [ ] Coluna de resultados tem apenas números
- [ ] Não há linhas vazias no meio
- [ ] Nome das colunas está correto
- [ ] Aba está com o nome correto

## 📥 Template de Planilha

Copie este link para um template pronto:
[Em breve - link do template]

Ou crie do zero seguindo este formato mínimo:

```
Aba: Resultados Clientes

| Nome                      | Resultado |
|---------------------------|-----------|
| Cliente 1 (@username1)    | 0.00      |
| Cliente 2 (@username2)    | 0.00      |
| Cliente 3 (@username3)    | 0.00      |
```

## ❓ Perguntas Frequentes

### Posso ter mais de um username por linha?
Não. Apenas um cliente (um username) por linha.

### Posso deixar linhas vazias?
Sim, o programa ignora linhas vazias automaticamente.

### Preciso ordenar os dados?
Não, pode estar em qualquer ordem.

### Posso ter decimais com mais de 2 casas?
Sim (ex: 2.937), mas o valor em reais será arredondado para 2 casas.

### O username precisa existir?
Sim! Se o username não existir no Telegram, o envio falhará para aquele cliente.

---

**Dica Final**: Sempre teste com uma planilha de exemplo antes de usar com dados reais!
