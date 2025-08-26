@echo off
REM Script para Windows - Projeto de Infraestrutura
REM Execute este arquivo no PowerShell ou CMD

echo ================================
echo PROJETO DE INFRAESTRUTURA - WINDOWS
echo ================================
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERRO: Python nao encontrado!
    echo Por favor, instale Python 3.7+ de https://python.org
    pause
    exit /b 1
)

echo Python detectado! Executando script universal...
echo.

cd /d "%~dp0\..\cross-platform"
python universal-executor.py --practice1

echo.
echo ================================
echo Execucao concluida!
echo Verifique o arquivo: relatorio-automatico-pratica1.md
echo ================================
pause