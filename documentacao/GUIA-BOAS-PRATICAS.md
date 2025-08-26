# Guia de Boas Práticas - Projeto de Infraestrutura

## Orientações Gerais

### Captura de Telas
1. **Qualidade**: Use alta resolução e certifique-se de que o texto seja legível
2. **Foco**: Destaque as informações relevantes com setas, círculos ou caixas
3. **Contexto**: Inclua a linha de comando completa na captura
4. **Organização**: Salve as imagens na pasta `capturas-tela/` com nomes descritivos

### Análise e Documentação
1. **Mínimo de 3 linhas**: Cada análise deve ter pelo menos 3 linhas de texto tamanho 12
2. **Conexão teoria-prática**: Sempre relacione o resultado com conceitos teóricos
3. **Justificativa**: Explique o "porquê" dos resultados observados
4. **Interpretação**: Não apenas descreva, mas interprete os dados

### Estrutura de Nomenclatura para Capturas
```
capturas-tela/
├── pratica1/
│   ├── item-a-shell-atual.png
│   ├── item-b-uname-sistema.png
│   └── ...
├── pratica2/
│   ├── item-a-estrutura-diretorios.png
│   └── ...
└── ...
```

## Comandos Essenciais por Prática

### Prática 1 - Shell
- `echo $SHELL` - Identifica shell atual
- `uname -a` - Informações do sistema
- `pwd` - Diretório atual
- `history` - Histórico de comandos

### Prática 2 - Arquivos
- `mkdir -p` - Criação recursiva de diretórios
- `find` - Busca de arquivos
- `ls -la` - Listagem detalhada
- `du -sh` - Uso de espaço

### Prática 3 - Processos
- `ps aux` - Lista todos os processos
- `top/htop` - Monitoramento em tempo real
- `jobs` - Processos em background
- `kill` - Término de processos

### Prática 4 - Permissões
- `chmod` - Alteração de permissões
- `ls -la` - Visualização de permissões
- `whoami/id` - Informações de usuário
- `stat` - Detalhes de arquivo

### Prática 5 - Monitoramento
- `free -h` - Uso de memória
- `df -h` - Uso de disco
- `vmstat` - Estatísticas do sistema
- `netstat/ss` - Conexões de rede

## Critérios de Avaliação
- **Execução correta** dos comandos
- **Qualidade das capturas** de tela
- **Profundidade da análise** teórica
- **Conexão teoria-prática**
- **Organização** da documentação

## Dicas para Sucesso
1. Execute os comandos em ambiente Linux/Windows (use VM se necessário)
2. Teste os comandos antes de capturar a tela
3. Leia os manuais (`man comando`) para entender melhor
4. Relacione sempre com conceitos de aula
5. Seja específico nas análises, evite generalidades