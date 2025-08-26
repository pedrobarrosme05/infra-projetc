# PRÁTICA 2 - Gerenciamento de Arquivos e Diretórios

## Objetivos da Prática
- Dominar comandos de manipulação de arquivos e diretórios
- Compreender a estrutura hierárquica do sistema de arquivos
- Aplicar conceitos de organização e navegação em sistemas Unix/Linux

## Atividades a Realizar

### ITEM A: Criação de Estrutura de Diretórios
**Comandos a executar:**
```bash
mkdir -p ~/projeto_teste/{documentos,scripts,backup}
tree ~/projeto_teste || ls -R ~/projeto_teste
```

**Captura de tela:** _(Inserir aqui a captura evidenciando a estrutura criada)_

**Análise e Resposta:**
_(Explicar a importância da organização hierárquica e o uso de opções como -p no mkdir)_

---

### ITEM B: Manipulação de Arquivos
**Comandos a executar:**
```bash
touch ~/projeto_teste/documentos/arquivo1.txt
echo "Conteúdo de teste" > ~/projeto_teste/documentos/arquivo2.txt
cp ~/projeto_teste/documentos/arquivo2.txt ~/projeto_teste/backup/
ls -la ~/projeto_teste/documentos/
ls -la ~/projeto_teste/backup/
```

**Captura de tela:** _(Inserir aqui a captura evidenciando as operações)_

**Análise e Resposta:**
_(Analisar diferenças entre touch e redirecionamento, explicar conceito de cópia de arquivos)_

---

### ITEM C: Busca e Localização de Arquivos
**Comandos a executar:**
```bash
find ~/projeto_teste -name "*.txt"
find ~/projeto_teste -type f
find ~/projeto_teste -type d
```

**Captura de tela:** _(Inserir aqui a captura evidenciando os resultados de busca)_

**Análise e Resposta:**
_(Explicar critérios de busca, diferença entre arquivos e diretórios, uso de wildcards)_

---

### ITEM D: Informações de Arquivos e Espaço em Disco
**Comandos a executar:**
```bash
ls -lh ~/projeto_teste/documentos/
du -sh ~/projeto_teste/
df -h
```

**Captura de tela:** _(Inserir aqui a captura evidenciando as informações)_

**Análise e Resposta:**
_(Interpretar informações de tamanho, datas, e relacionar com gestão de recursos do sistema)_

---

## Conclusões da Prática
_(Síntese sobre importância do gerenciamento eficiente de arquivos em sistemas operacionais)_

## Referências Consultadas
- Manual do comando find (man find)
- Manual do comando ls (man ls)
- _(Outras referências utilizadas)_

---
**Data de Execução:** ___________
**Ambiente:** ___________