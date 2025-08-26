# PRÁTICA 5 - Monitoramento do Sistema

## Objetivos da Prática
- Aplicar ferramentas de monitoramento de recursos do sistema
- Compreender métricas de performance e utilização
- Relacionar dados de monitoramento com conceitos de gestão de recursos

## Atividades a Realizar

### ITEM A: Monitoramento de CPU e Memória
**Comandos a executar:**
```bash
free -h
cat /proc/meminfo | head -10
uptime
cat /proc/loadavg
lscpu | head -10
```

**Captura de tela:** _(Inserir aqui a captura evidenciando uso de memória e CPU)_

**Análise e Resposta:**
_(Interpretar dados de memória RAM, swap, load average e informações de CPU. Relacionar com conceitos de gestão de recursos do SO)_

---

### ITEM B: Monitoramento de Armazenamento
**Comandos a executar:**
```bash
df -h
du -sh /*
lsblk
iostat 1 3 || sar -d 1 3
```

**Captura de tela:** _(Inserir aqui a captura evidenciando uso de disco)_

**Análise e Resposta:**
_(Analisar uso de espaço em disco, partições, I/O statistics. Relacionar com gestão de sistema de arquivos)_

---

### ITEM C: Monitoramento de Rede e Conectividade
**Comandos a executar:**
```bash
ifconfig || ip addr show
netstat -tuln | head -10
ss -tuln | head -10
ping -c 4 8.8.8.8
```

**Captura de tela:** _(Inserir aqui a captura evidenciando configuração e conectividade de rede)_

**Análise e Resposta:**
_(Interpretar configurações de interface de rede, portas abertas, conectividade. Preparação para conceitos de rede da Fase 2)_

---

### ITEM D: Logs do Sistema e Eventos
**Comandos a executar:**
```bash
journalctl --since "1 hour ago" | tail -20
dmesg | tail -20
last | head -10
who
w
```

**Captura de tela:** _(Inserir aqui a captura evidenciando logs e usuários)_

**Análise e Resposta:**
_(Analisar logs do sistema, eventos recentes, sessões de usuários. Relacionar com auditoria e troubleshooting)_

---

### ITEM E: Monitoramento em Tempo Real
**Comandos a executar:**
```bash
top -n 1
htop -n 1 || top -n 1
vmstat 1 3
iotop -n 1 || top -n 1
```

**Captura de tela:** _(Inserir aqui a captura evidenciando monitoramento dinâmico)_

**Análise e Resposta:**
_(Comparar diferentes ferramentas de monitoramento, interpretar métricas em tempo real, importância para administração proativa)_

---

## Conclusões da Prática
_(Síntese sobre importância do monitoramento contínuo para manutenção e otimização de sistemas)_

## Referências Consultadas
- Manual do comando free (man free)
- Manual do comando df (man df)
- _(Outras referências utilizadas)_

---
**Data de Execução:** ___________
**Ambiente:** ___________