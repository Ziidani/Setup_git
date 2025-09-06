# Script de Configuração Automática do Git
Este projeto fornece um script Python para automatizar a configuração inicial de repositórios Git, funcionando em Windows, Linux e macOS.

## 📋 Descrição
O script setup_git.py simplifica o processo de inicialização de repositórios Git, executando automaticamente todos os comandos necessários para começar a versionar seu projeto.

## ✨ Funcionalidades
```bash
✅ Multiplataforma: Compatível com Windows, Linux e macOS

✅ Verificação automática: Confirma se o Git está instalado

✅ Configuração interativa: Solicita o nome do repositório

✅ Inicialização completa: Executa git init, git add . e commit inicial

✅ Configuração de usuário: Opção para configurar nome e email do Git

✅ Repositório remoto: Suporte para adicionar origem e fazer push

✅ Interface colorida: Feedback visual colorido no terminal

✅ Tratamento de erros: Robustez contra operações falhas
```

## 🚀 Como Usar
Pré-requisitos
Python 3.9 ou superior

Git instalado no sistema

## Instalação e Execução

1. Salve o script em um arquivo chamado setup_git.py

2. Execute o script:
```bash
python setup_git.py
```
4. Digite o nome do repositório

5. Configure opcionalmente seu usuário Git

6. Adicione um repositório remoto (opcional)

## Para sistemas Unix/Linux/macOS:
Torne o script executável:
```bash
chmod +x setup_git.py
./setup_git.py
```
## 📝 Exemplo de Uso
```bash
$ python setup_git.py
==================================================
CONFIGURAÇÃO DO REPOSITÓRIO GIT
==================================================
Digite o nome do repositório: meu-projeto-incrivel
Inicializando repositório Git...
Repositório Git inicializado com sucesso!
Adicionando arquivos ao staging...
Arquivos adicionados ao staging!
Deseja configurar nome e email do Git? (s/N): s
Digite seu nome: João Silva
Digite seu email: joao@exemplo.com
Informações do usuário configuradas!
Fazendo primeiro commit...
Primeiro commit realizado com sucesso!
Mensagem do commit: Initial commit: meu-projeto-incrivel

Status do repositório:
On branch main
nothing to commit, working tree clean

Informações do repositório:
Nome: meu-projeto-incrivel
Diretório: /caminho/do/projeto
Branch: main

Deseja adicionar um repositório remoto? (s/N): s
Digite a URL do repositório remoto: https://github.com/usuario/meu-projeto-incrivel.git
Repositório remoto configurado!
Deseja fazer push para o repositório remoto? (s/N): s
Fazendo push para o repositório remoto...

==================================================
CONFIGURAÇÃO DO GIT CONCLUÍDA!
Repositório: meu-projeto-incrivel
==================================================
```

## 🛠️ Comandos Executados pelo Script
O script automatiza os seguintes comandos Git:

1. git init - Inicializa o repositório

2. git add . - Adiciona todos os arquivos ao staging

3. git config user.name "Nome" - Configura nome do usuário (opcional)

4. git config user.email "email@exemplo.com" - Configura email (opcional)

5. git commit -m "Initial commit: NOME_DO_REPOSITORIO" - Commit inicial

6. git remote add origin URL_DO_REPOSITORIO - Adiciona repositório remoto (opcional)

7. git push -u origin BRANCH_PRINCIPAL - Push para o repositório remoto (opcional)


## 🔧 Personalização
Você pode personalizar o script editando as seguintes partes:

```
Mensagem de commit: Modifique a variável commit_message na função make_initial_commit()

Cores do terminal: Ajuste as cores na classe Colors

Comportamento padrão: Modifique as opções padrão nas funções interativas
```
## ❌ Solução de Problemas
Erro: "Git não está instalado"

Solução: Instale o Git a partir de git-scm.com

Erro: Permissão negada ao executar o script

Solução: No Linux/macOS, execute chmod +x setup_git.py primeiro

Erro: Comando não reconhecido no Windows

Solução: Certifique-se de que o Git está adicionado ao PATH do sistema

# 📄 Licença
Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](license) para mais detalhes.

## 🤝 Contribuindo
Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer um fork do projeto

2. Criar uma branch para sua feature (git checkout -b feature/AmazingFeature)

3. Commitar suas mudanças (git commit -m 'Add some AmazingFeature')

4. Fazer push para a branch (git push origin feature/AmazingFeature)

5. Abrir um Pull Request

# 📞 Suporte
Se você encontrar problemas ou tiver dúvidas:

1. Verifique se o Git está instalado corretamente

2. Confirme que está executando o script no diretório correto do projeto





