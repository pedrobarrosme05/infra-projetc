# Guia de Instalação Multiplataforma

## 🖥️ Execução em Qualquer Sistema Operacional

Este projeto foi refatorado para funcionar perfeitamente em **Windows**, **macOS** e **Linux** usando scripts adaptativos e um executor universal em Python.

## 📋 Pré-requisitos

### Todos os Sistemas
- **Python 3.7+** (obrigatório)
- Terminal/Command Prompt/PowerShell

### Instalação do Python por Sistema:

#### 🪟 Windows
```bash
# Baixe de: https://python.org
# Ou use Chocolatey:
choco install python

# Ou use Microsoft Store:
# Busque por "Python 3.11" na Microsoft Store
```

#### 🍎 macOS
```bash
# Usando Homebrew (recomendado):
brew install python3

# Ou baixe de: https://python.org
```

#### 🐧 Linux
```bash
# Ubuntu/Debian:
sudo apt update && sudo apt install python3

# CentOS/RHEL:
sudo yum install python3

# Fedora:
sudo dnf install python3
```

## 🚀 Como Executar

### Método 1: Scripts Específicos do Sistema (Recomendado)

#### Windows
```cmd
# Navegue até a pasta do projeto
cd infra-project\scripts\windows
# Execute o script
executar-pratica1.bat
```

#### macOS
```bash
# Navegue até a pasta do projeto
cd infra-project/scripts/macos
# Execute o script
./executar-pratica1.sh
```

#### Linux
```bash
# Navegue até a pasta do projeto
cd infra-project/scripts/linux
# Execute o script
./executar-pratica1.sh
```

### Método 2: Executor Universal Direto

Em qualquer sistema:
```bash
# Navegue até a pasta cross-platform
cd infra-project/scripts/cross-platform

# Execute diretamente
python3 universal-executor.py --practice1
```

## 🎯 O que Acontece Automaticamente

1. **Detecção do Sistema**: O script identifica automaticamente Windows/macOS/Linux
2. **Comandos Adaptativos**: Executa comandos equivalentes para cada SO:
   - Linux/macOS: `ls -la`, `ps aux`, `uname -a`
   - Windows: `Get-ChildItem`, `Get-Process`, `systeminfo`
3. **Relatório Automatizado**: Gera arquivo markdown com todos os resultados
4. **Formatação Consistente**: Mesma estrutura de saída independente do SO

## 📁 Arquivos Gerados

Após a execução, você encontrará:
- `relatorio-automatico-pratica1.md` - Relatório completo com resultados
- Outputs no terminal para captura de tela imediata

## 🔧 Solução de Problemas

### Erro: "Python não encontrado"
- Verifique se Python está no PATH do sistema
- Reinstale Python marcando "Add to PATH" na instalação

### Erro: "Comando não reconhecido"
- No Windows, use PowerShell (não CMD tradicional)
- No macOS/Linux, verifique permissões dos scripts: `chmod +x *.sh`

### Diferenças entre Sistemas
- **Windows**: Usa PowerShell cmdlets (Get-ChildItem, Get-Process)
- **Unix**: Usa comandos tradicionais (ls, ps, uname)
- Ambos geram saídas equivalentes para análise

## 💡 Vantagens da Abordagem Multiplataforma

✅ **Um único projeto** funciona em todos os SOs  
✅ **Comandos adaptativos** para cada ambiente  
✅ **Relatórios consistentes** independente da plataforma  
✅ **Scripts otimizados** para cada sistema  
✅ **Verificação automática** de dependências  

---

🎯 **Resultado**: Mesma experiência educacional em qualquer sistema operacional!