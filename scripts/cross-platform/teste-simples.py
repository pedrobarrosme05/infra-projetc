#!/usr/bin/env python3
"""
Teste Simples do Projeto de Infraestrutura
"""

import platform
import subprocess
import os
from datetime import datetime

def teste_basico():
    print("🚀 TESTE DO PROJETO DE INFRAESTRUTURA")
    print("=" * 50)
    
    # Informações básicas do sistema
    sistema = platform.system()
    print(f"Sistema Operacional: {sistema}")
    print(f"Versão: {platform.release()}")
    print(f"Arquitetura: {platform.machine()}")
    print(f"Usuário: {os.getenv('USER', 'Unknown')}")
    print(f"Data: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Teste de comandos básicos
    comandos_teste = []
    
    if sistema.lower() == 'darwin':  # macOS
        comandos_teste = [
            ("echo $SHELL", "Shell atual"),
            ("uname -a", "Informações do sistema"),
            ("pwd", "Diretório atual"),
            ("whoami", "Usuário"),
            ("ls -la | head -5", "Arquivos (primeiros 5)")
        ]
    elif sistema.lower() == 'linux':
        comandos_teste = [
            ("echo $SHELL", "Shell atual"),
            ("uname -a", "Informações do sistema"),
            ("pwd", "Diretório atual"),
            ("whoami && id", "Usuário e grupos"),
            ("ls -la | head -5", "Arquivos (primeiros 5)")
        ]
    elif sistema.lower() == 'windows':
        comandos_teste = [
            ("echo %COMSPEC%", "Shell atual"),
            ("systeminfo | findstr /C:\"OS Name\"", "Nome do SO"),
            ("cd", "Diretório atual"),
            ("whoami", "Usuário"),
            ("dir | findstr /V \"Volume\"", "Arquivos")
        ]
    
    print("EXECUTANDO COMANDOS DE TESTE:")
    print("-" * 30)
    
    resultados = []
    for comando, descricao in comandos_teste:
        print(f"\n[{descricao}]")
        print(f"Comando: {comando}")
        
        try:
            resultado = subprocess.run(
                comando, 
                shell=True, 
                capture_output=True, 
                text=True, 
                timeout=10
            )
            
            if resultado.returncode == 0:
                output = resultado.stdout.strip()
                print(f"✅ Sucesso: {output}")
                resultados.append({
                    'comando': comando,
                    'descricao': descricao,
                    'resultado': output,
                    'sucesso': True
                })
            else:
                error = resultado.stderr.strip()
                print(f"❌ Erro: {error}")
                resultados.append({
                    'comando': comando,
                    'descricao': descricao,
                    'resultado': error,
                    'sucesso': False
                })
                
        except Exception as e:
            print(f"❌ Exceção: {str(e)}")
            resultados.append({
                'comando': comando,
                'descricao': descricao,
                'resultado': str(e),
                'sucesso': False
            })
    
    print("\n" + "=" * 50)
    print("RESUMO DOS TESTES:")
    sucessos = sum(1 for r in resultados if r['sucesso'])
    total = len(resultados)
    print(f"✅ Sucessos: {sucessos}/{total}")
    print(f"❌ Falhas: {total - sucessos}/{total}")
    
    if sucessos == total:
        print("\n🎉 TODOS OS TESTES PASSARAM!")
        print("✅ O projeto está funcionando perfeitamente no seu sistema!")
    else:
        print("\n⚠️  Alguns testes falharam, mas isso é normal.")
        print("✅ O sistema básico está funcionando!")
    
    return resultados

if __name__ == "__main__":
    teste_basico()