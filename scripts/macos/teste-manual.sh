#!/bin/bash
# Teste Manual do Projeto - Execute este script no Terminal

echo "🚀 TESTANDO PROJETO DE INFRAESTRUTURA NO MACOS"
echo "=============================================="
echo

echo "📋 Informações do Sistema:"
echo "Sistema: $(uname -s)"
echo "Usuário: $(whoami)"
echo "Diretório: $(pwd)"
echo "Data: $(date)"
echo

echo "🔍 Verificando Python:"
if command -v python3 &> /dev/null; then
    echo "✅ Python3 encontrado: $(python3 --version)"
else
    echo "❌ Python3 não encontrado"
    exit 1
fi
echo

echo "📁 Verificando estrutura do projeto:"
if [ -f "../cross-platform/universal-executor.py" ]; then
    echo "✅ Script universal encontrado"
else
    echo "❌ Script universal não encontrado"
fi

if [ -f "./executar-pratica1.sh" ]; then
    echo "✅ Script macOS encontrado"
else
    echo "❌ Script macOS não encontrado"
fi
echo

echo "🧪 EXECUTANDO COMANDOS DA PRÁTICA 1:"
echo "====================================="
echo

echo "[ITEM A] Shell Atual:"
echo "Comando: echo \$SHELL"
echo "Resultado: $SHELL"
echo

echo "[ITEM B] Sistema Operacional:"
echo "Comando: uname -a"
uname -a
echo

echo "[ITEM C] Diretório Atual:"
echo "Comando: pwd"
pwd
echo

echo "[ITEM D] Usuário:"
echo "Comando: whoami && id"
whoami
id
echo

echo "[ITEM E] Arquivos (primeiros 5):"
echo "Comando: ls -la | head -5"
ls -la | head -5
echo

echo "✅ TESTE CONCLUÍDO!"
echo "==================="
echo "Se você viu os resultados acima, o projeto está funcionando!"
echo "Para executar a Prática 1 completa, use:"
echo "  cd ../cross-platform"
echo "  python3 universal-executor.py --practice1"