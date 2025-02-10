# Fastapi-tpl

## Sobre

Modelo de estrutura inicial para projetos em fastapi

## Tabela de Conteudos

- [Fastapi-tpl](#fastapi-tpl)
  - [Sobre](#sobre)
  - [Tabela de Conteudos](#tabela-de-conteudos)
  - [Status do projeto](#status-do-projeto)
    - [Recursos](#recursos)
    - [Pre-requisitos](#pre-requisitos)
  - [Utilizando este template](#utilizando-este-template)
    - [Dependencias](#dependencias)
      - [Gerar Secret Key](#gerar-secret-key)
    - [Banco de Dados](#banco-de-dados)
      - [Inicializar o banco de dados](#inicializar-o-banco-de-dados)
      - [Criando e aplicando Migracoes](#criando-e-aplicando-migracoes)
      - [Extras](#extras)
    - [Tecnologias](#tecnologias)
    - [Testes](#testes)
    - [Desenvolvimento](#desenvolvimento)
    - [Documentacao](#documentacao)
    - [Deploy](#deploy)
  - [Codigo de Conduta](#codigo-de-conduta)
  - [Contribuindo](#contribuindo)
  - [Autor](#autor)
  - [Creditos](#creditos)
  - [Licenca](#licenca)

## Status do projeto

Em desenvolvimento

### Recursos

- [ ] Aplicação base
- [ ] Database
- [ ] Logging
- [ ] Tarefas
- [ ] Autenticação
- [ ] Permissões

### Pre-requisitos

Antes de começar, você vai precisar ter instalado em sua máquina as seguintes ferramentas:
[Git](https://git-scm.com), [Python](https://python.org).  
Além disto é bom ter um editor para trabalhar com o código como
[VSCode](https://code.visualstudio.com/), [Notepad++](https://notepad-plus-plus.org/), [Helix](https://helix-editor.com/), [Neovim](https://neovim.io/) ou [Scite](https://scintilla.org/SciTE.html) .

## Utilizando este template

Clonar este repositório e executar o comando:

```bash

```

```powershell

```

### Dependencias

Acessar o diretório da aplicação

```bash
cd <Nome do projeto/aplicação>
```

Instalar o Ambiente virtual python VirtualEnv

```bash
python -m venv .venv --upgrade-deps
```

Habilitar o ambiente virtual python

```bash
# Linux
source .venv\bin\activate
# Windows
.venv/Scripts/activate
```
Instalar as dependências do projeto:

```bash
# Linux
make install
# Windows
.\run.cmd --install
```

Instalar as dependências de desenvolvimento do projeto:

```bash
# Linux
make install-dev
# Windows
.\run.cmd --install-dev
```

Instalar as dependências de linter do projeto:

```bash
# Linux
make install-lint
# Windows
.\run.cmd --install-lint
```

Instalar as dependências de testes do projeto:

```bash
# Linux
make install-test
# Windows
.\run.cmd --install-test
```

#### Gerar Secret Key

Para gerar o secret key da aplicação usando python execute:

```python
import secrets
secrets.token_urlsafe(32)
```

Copiar o arquivo ex.secrets.toml para .secrets.toml.  
Este arquivo deve ser adicionado em seu arquivo .gitignore, pois não deve ser carregado no repositório, por conter informações privadas, como senhas e tokens.
Inserir a chave gerada no arquivo .secrets.toml

### Banco de Dados

#### Inicializar o banco de dados

Inicialize o Alembic no projeto:

```powershell
alembic init migrations
```

Atualize o arquivo alembic.ini com a URL do banco de dados:

```text
# alembic.ini
sqlalchemy.url = sqlite:///./test.db
```

Atualize o arquivo env.py para usar SQLModel:

```text
...
from sqlmodel import SQLModel
...
from app.models import Tasks
target_metadata = SQLModel.metadata
...
```

#### Criando e aplicando Migracoes

Crie uma nova migração:

```powershell
alembic revision --autogenerate -m "create tasks table"
```

Aplique a migração:

```powershell
alembic upgrade head
```

#### Extras

[Powershell](./powershell.md)

Configurações do [vscode](./vscode.md)

### Tecnologias

[Dynaconf](https://www.dynaconf.com/), [Python](https://python.org/), [MkDocs](https://www.mkdocs.org/)

### Testes

Para realizar testes, alterar a constante env do arquivo settings.toml para "testing"

Para realizar todos os testes execute o comando:

```bash
# Linux
make test
# Windows
.\run.cmd --test
```

Para ver o relatório de testes em html:
Abrir no navegador o arquivo index.html da pasta htmlcov.

Para selecionar testes selecionados, adicionar aos testes desejados:

```text
...
@pytest.mark.esp
```

Executar o comando:

```
```powershell
.\run.cmd --test-run esp
```

### Desenvolvimento

Para rodar o programa:

```powershell
start
```

### Documentacao

A documentação utiliza [mkdocs](https://www.mkdocs.org/) com [material for mkdocs](https://squidfunk.github.io/mkdocs-material/), editar o arquivo [mkdocs.yml](./mkdocs.yml) para alterar as formatações e estilos.  
Para atualizar a documentação:  
Atualizar os arquivos README.md, CODE_OF_CONDUCT.md, CONTRIBUTING.md, CREDITS.md, LICENSE.txt  
Rodar os comandos:

```bash
# Para copiar os arquivos necessários:
# Linux
make docs-prepare
# Windows
.\run.cmd --docs-prepare
# Para inserir na documentação o relatório de testes (coverage) execute
# Linux
make docs-coverage
# Windows
.\run.cmd --docs-coverage
# Para gerar a documentacao
# Linux
make docs
# Windows
.\run.cmd --docs
```

### Deploy

## Codigo de Conduta

[Código de Conduta](./code_of_conduct.md)

## Contribuindo

[Contribuindo](./contributing.md)

## Autor

[Valmir França](https://vf79.com.br)

## Creditos

[Creditos](./credits.md)

## Licenca

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./license.txt)
