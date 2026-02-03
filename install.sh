#!/bin/bash

echo "=========================================="
echo "  Sistema de Cobrança via Telegram"
echo "  Instalação Automática"
echo "=========================================="
echo ""

# Verifica se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado!"
    echo "Instale o Python 3.8 ou superior e tente novamente."
    exit 1
fi

echo "✅ Python $(python3 --version) encontrado"
echo ""

# Verifica se pip está instalado
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 não encontrado!"
    echo "Instale o pip3 e tente novamente."
    exit 1
fi

echo "✅ pip3 encontrado"
echo ""

# Instala dependências
echo "📦 Instalando dependências..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Instalação concluída com sucesso!"
    echo ""
    echo "=========================================="
    echo "  Próximos Passos"
    echo "=========================================="
    echo ""
    echo "1. Obtenha suas credenciais do Telegram:"
    echo "   - Acesse: https://my.telegram.org"
    echo "   - Anote o API ID e API Hash"
    echo ""
    echo "2. Obtenha as credenciais do Google Sheets:"
    echo "   - Acesse: https://console.cloud.google.com/"
    echo "   - Baixe o arquivo credentials.json"
    echo "   - Coloque nesta pasta"
    echo ""
    echo "3. Execute o programa:"
    echo "   python3 main.py"
    echo ""
    echo "=========================================="
else
    echo ""
    echo "❌ Erro na instalação!"
    echo "Verifique os erros acima e tente novamente."
    exit 1
fi
