#!/usr/bin/env python3
"""
Script Universal para Projeto de Infraestrutura
Funciona em Windows, macOS e Linux automaticamente
"""

import os
import sys
import platform
import subprocess
import json
from datetime import datetime

class InfraProject:
    def __init__(self):
        self.os_type = platform.system().lower()
        self.is_windows = self.os_type == 'windows'
        self.is_macos = self.os_type == 'darwin'
        self.is_linux = self.os_type == 'linux'
        
    def detect_environment(self):
        """Detecta o ambiente e retorna informações do sistema"""
        info = {
            'sistema': platform.system(),
            'versao': platform.release(),
            'arquitetura': platform.machine(),
            'usuario': os.getenv('USER') or os.getenv('USERNAME'),
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        return info
    
    def run_command(self, command, description=""):
        """Executa comando de forma segura independente do SO"""
        try:
            if self.is_windows:
                # No Windows, usar PowerShell para comandos mais consistentes
                if command.startswith('ls '):
                    command = command.replace('ls ', 'Get-ChildItem ')
                elif command == 'pwd':
                    command = 'Get-Location'
                elif command.startswith('ps '):
                    command = command.replace('ps ', 'Get-Process ')
                
            result = subprocess.run(
                command, 
                shell=True, 
                capture_output=True, 
                text=True, 
                timeout=30
            )
            
            return {
                'success': result.returncode == 0,
                'output': result.stdout.strip(),
                'error': result.stderr.strip(),
                'command': command,
                'description': description
            }
        except subprocess.TimeoutExpired:
            return {
                'success': False,
                'output': '',
                'error': 'Comando expirou (timeout)',
                'command': command,
                'description': description
            }
        except Exception as e:
            return {
                'success': False,
                'output': '',
                'error': str(e),
                'command': command,
                'description': description
            }
    
    def get_shell_commands(self):
        """Retorna comandos adaptados para cada SO"""
        if self.is_windows:
            return {
                'shell_info': 'echo $env:PSVersionTable.PSVersion',
                'system_info': 'systeminfo | findstr /C:"OS Name" /C:"OS Version"',
                'current_dir': 'Get-Location',
                'list_files': 'Get-ChildItem -Force | Select-Object Mode,LastWriteTime,Length,Name',
                'user_info': 'whoami',
                'processes': 'Get-Process | Select-Object -First 10 Id,ProcessName,CPU,WorkingSet',
                'memory_info': 'Get-ComputerInfo | Select-Object TotalPhysicalMemory,AvailablePhysicalMemory',
                'disk_info': 'Get-WmiObject -Class Win32_LogicalDisk | Select-Object DeviceID,Size,FreeSpace'
            }
        else:  # macOS e Linux
            return {
                'shell_info': 'echo $SHELL',
                'system_info': 'uname -a',
                'current_dir': 'pwd',
                'list_files': 'ls -la',
                'user_info': 'whoami && id',
                'processes': 'ps aux | head -10',
                'memory_info': 'free -h 2>/dev/null || vm_stat',
                'disk_info': 'df -h'
            }
    
    def execute_practice1(self):
        """Executa todos os comandos da Prática 1"""
        print("=" * 60)
        print("PRÁTICA 1 - INTRODUÇÃO AO SHELL")
        print(f"Sistema: {platform.system()} {platform.release()}")
        print(f"Data: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)
        
        commands = self.get_shell_commands()
        results = []
        
        # Item A: Shell Info
        print("\n[ITEM A] Informações do Shell")
        result = self.run_command(commands['shell_info'], "Identificação do shell atual")
        results.append(result)
        self.print_result(result)
        
        # Item B: System Info
        print("\n[ITEM B] Informações do Sistema")
        result = self.run_command(commands['system_info'], "Informações do sistema operacional")
        results.append(result)
        self.print_result(result)
        
        # Item C: Directory Info
        print("\n[ITEM C] Diretório Atual")
        result = self.run_command(commands['current_dir'], "Diretório de trabalho atual")
        results.append(result)
        self.print_result(result)
        
        result = self.run_command(commands['list_files'], "Listagem de arquivos")
        results.append(result)
        self.print_result(result)
        
        # Item D: User Info
        print("\n[ITEM D] Informações do Usuário")
        result = self.run_command(commands['user_info'], "Informações do usuário atual")
        results.append(result)
        self.print_result(result)
        
        return results
    
    def print_result(self, result):
        """Imprime resultado de forma formatada"""
        print(f"Comando: {result['command']}")
        if result['success']:
            print(f"Resultado:\n{result['output']}")
        else:
            print(f"ERRO: {result['error']}")
        print("-" * 40)
    
    def generate_report(self, results, practice_num=1):
        """Gera relatório em markdown"""
        report = f"""# RELATÓRIO PRÁTICA {practice_num} - GERADO AUTOMATICAMENTE

## Informações do Ambiente
- **Sistema Operacional**: {platform.system()} {platform.release()}
- **Arquitetura**: {platform.machine()}
- **Usuário**: {os.getenv('USER') or os.getenv('USERNAME')}
- **Data de Execução**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Resultados dos Comandos

"""
        
        for i, result in enumerate(results, 1):
            report += f"""### Comando {i}: {result['description']}

**Comando executado:**
```bash
{result['command']}
```

**Resultado:**
```
{result['output'] if result['success'] else f"ERRO: {result['error']}"}
```

**Análise:** _(Adicione aqui sua análise conectando com conceitos teóricos)_

---

"""
        
        return report

def main():
    """Função principal"""
    project = InfraProject()
    
    print("🚀 PROJETO DE INFRAESTRUTURA - EXECUTOR UNIVERSAL")
    print(f"📱 Sistema detectado: {platform.system()}")
    
    if len(sys.argv) > 1 and sys.argv[1] == '--practice1':
        results = project.execute_practice1()
        
        # Gerar relatório
        report = project.generate_report(results, 1)
        
        # Salvar relatório
        try:
            with open('relatorio-automatico-pratica1.md', 'w', encoding='utf-8') as f:
                f.write(report)
            print(f"\n✅ Relatório salvo em: relatorio-automatico-pratica1.md")
        except Exception as e:
            print(f"\n❌ Erro ao salvar relatório: {e}")
            
    else:
        print("\nUso:")
        print("  python3 universal-executor.py --practice1")
        print("\nOpções disponíveis:")
        print("  --practice1    Executa todos os comandos da Prática 1")
        
        # Mostrar informações do ambiente
        env_info = project.detect_environment()
        print(f"\n📊 Ambiente detectado:")
        for key, value in env_info.items():
            print(f"  {key}: {value}")

if __name__ == "__main__":
    main()