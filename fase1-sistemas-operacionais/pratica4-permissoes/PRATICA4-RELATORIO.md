# PRÁTICA 4 - Permissões e Segurança

## Objetivos da Prática
- Compreender o sistema de permissões em ambientes Unix/Linux
- Aplicar comandos de alteração de permissões e propriedade
- Relacionar conceitos de segurança com práticas de administração

## Atividades a Realizar

### ITEM A: Análise de Permissões de Arquivos
**Comandos a executar:**
```bash
ls -la ~/
ls -la /etc/passwd
ls -la /bin/ls
stat ~/projeto_teste/documentos/arquivo1.txt
```

**Captura de tela:** _(Inserir aqui a captura evidenciando as permissões)_

**Análise e Resposta:**
_(Explicar notação octal e simbólica de permissões, diferenças entre rwx para proprietário, grupo e outros. Relacionar com conceitos de segurança do SO)_

---

### ITEM B: Modificação de Permissões
**Comandos a executar:**
```bash
chmod 644 ~/projeto_teste/documentos/arquivo1.txt
ls -la ~/projeto_teste/documentos/arquivo1.txt
chmod u+x ~/projeto_teste/documentos/arquivo1.txt
ls -la ~/projeto_teste/documentos/arquivo1.txt
chmod go-r ~/projeto_teste/documentos/arquivo1.txt
ls -la ~/projeto_teste/documentos/arquivo1.txt
```

**Captura de tela:** _(Inserir aqui a captura evidenciando as mudanças de permissão)_

**Análise e Resposta:**
_(Analisar diferentes formas de alterar permissões: octal vs simbólica, impacto na segurança e funcionalidade)_

---

### ITEM C: Propriedade de Arquivos e Grupos
**Comandos a executar:**
```bash
whoami
groups
id
ls -la ~/projeto_teste/documentos/
```

**Captura de tela:** _(Inserir aqui a captura evidenciando informações de usuário e grupo)_

**Análise e Resposta:**
_(Explicar conceitos de UID, GID, grupos primários e secundários, relação com controle de acesso)_

---

### ITEM D: Permissões Especiais e Diretórios
**Comandos a executar:**
```bash
mkdir ~/teste_permissoes
chmod 755 ~/teste_permissoes
ls -ld ~/teste_permissoes
chmod 700 ~/teste_permissoes
ls -ld ~/teste_permissoes
touch ~/teste_permissoes/arquivo_teste.txt
ls -la ~/teste_permissoes/
```

**Captura de tela:** _(Inserir aqui a captura evidenciando permissões de diretório)_

**Análise e Resposta:**
_(Explicar diferença entre permissões de arquivos e diretórios, importância do 'x' em diretórios para navegação)_

---

## Conclusões da Prática
_(Síntese sobre importância das permissões para segurança e controle de acesso em sistemas multiusuário)_

## Referências Consultadas
- Manual do comando chmod (man chmod)
- Manual do comando ls (man ls)
- _(Outras referências utilizadas)_

---
**Data de Execução:** ___________
**Ambiente:** ___________