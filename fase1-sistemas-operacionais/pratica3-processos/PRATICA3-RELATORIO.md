# PRÁTICA 3 - Gerenciamento de Processos

## Objetivos da Prática
- Compreender o conceito de processos no sistema operacional
- Aplicar comandos de monitoramento e controle de processos
- Relacionar teoria de escalonamento com a prática de gerenciamento

## Atividades a Realizar

### ITEM A: Visualização de Processos Ativos
**Comandos a executar:**
```bash
ps aux | head -10
ps -ef | head -10
top -n 1 | head -20
```

**Captura de tela:** _(Inserir aqui a captura evidenciando os processos listados)_

**Análise e Resposta:**
_(Explicar estrutura da tabela de processos: PID, PPID, CPU, memória. Relacionar com conceitos de scheduling e estados de processo)_

---

### ITEM B: Criação e Controle de Processos
**Comandos a executar:**
```bash
sleep 100 &
jobs
ps aux | grep sleep
kill %1
jobs
```

**Captura de tela:** _(Inserir aqui a captura evidenciando criação e término do processo)_

**Análise e Resposta:**
_(Analisar execução em background (&), identificação de jobs, uso de sinais para controle de processos)_

---

### ITEM C: Monitoramento de Recursos por Processo
**Comandos a executar:**
```bash
htop -n 1 || top -n 1
ps aux --sort=-%cpu | head -10
ps aux --sort=-%mem | head -10
```

**Captura de tela:** _(Inserir aqui a captura evidenciando uso de recursos)_

**Análise e Resposta:**
_(Interpretar consumo de CPU e memória, relacionar com algoritmos de escalonamento e gestão de recursos)_

---

### ITEM D: Processos do Sistema e Hierarquia
**Comandos a executar:**
```bash
pstree | head -20
ps axjf | head -20
echo $$
ps -p $$
```

**Captura de tela:** _(Inserir aqui a captura evidenciando hierarquia de processos)_

**Análise e Resposta:**
_(Explicar conceito de processo pai/filho, PID do shell atual, estrutura hierárquica de processos no SO)_

---

## Conclusões da Prática
_(Síntese sobre importância do gerenciamento de processos para performance e estabilidade do sistema)_

## Referências Consultadas
- Manual do comando ps (man ps)
- Manual do comando kill (man kill)
- _(Outras referências utilizadas)_

---
**Data de Execução:** ___________
**Ambiente:** ___________