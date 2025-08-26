#!/bin/bash
# Script para verificar ambiente e executar comandos básicos da Prática 1

echo "=== VERIFICAÇÃO DE AMBIENTE - PRÁTICA 1 ==="
echo "Data/Hora: $(date)"
echo "Sistema: $(uname -s)"
echo "Usuário: $(whoami)"
echo ""

echo "=== COMANDOS DA PRÁTICA 1 ==="
echo ""

echo "ITEM A: Shell Atual"
echo "Comando: echo \$SHELL"
echo "Resultado: $SHELL"
echo ""

echo "ITEM B: Informações do Sistema"
echo "Comando: uname -a"
uname -a
echo ""

echo "ITEM C: Diretório e Navegação"
echo "Comando: pwd"
pwd
echo "Comando: ls -la | head -10"
ls -la | head -10
echo ""

echo "ITEM D: Histórico (últimos 5 comandos)"
echo "Comando: history | tail -5"
history | tail -5
echo ""

echo "=== VERIFICAÇÃO CONCLUÍDA ==="
echo "ATENÇÃO: Capture a tela deste output para sua documentação!"