#!/bin/bash
# Script para macOS/Linux - Projeto de Infraestrutura

echo "================================"
echo "PROJETO DE INFRAESTRUTURA - UNIX"
echo "Sistema: $(uname -s)"
echo "================================"
echo

# Verificar se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ ERRO: Python3 não encontrado!"
    echo "📥 Por favor, instale Python 3.7+ do seu gerenciador de pacotes:"
    echo "   - macOS: brew install python3"
    echo "   - Ubuntu/Debian: sudo apt install python3"
    echo "   - CentOS/RHEL: sudo yum install python3"
    exit 1
fi

echo "✅ Python3 detectado! Executando script universal..."
echo

# Navegar para o diretório do script universal
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/../cross-platform"

python3 universal-executor.py --practice1

echo
echo "================================"
echo "✅ Execução concluída!"
echo "📄 Verifique o arquivo: relatorio-automatico-pratica1.md"
echo "================================"