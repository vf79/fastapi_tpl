# Fastapi-tpl

## Sobre

Modelo de estrutura inicial para projetos em fastapi.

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
      - [Taskfile](#taskfile)
    - [Tecnologias](#tecnologias)
    - [Testes](#testes)
    - [Desenvolvimento](#desenvolvimento)
    - [Documentacao](#documentacao)
  - [Codigo de Conduta](#codigo-de-conduta)
  - [Contribuindo](#contribuindo)
  - [Autor](#autor)
  - [Creditos](#creditos)
  - [Licenca](#licenca)

## Status do projeto

Em desenvolvimento

### Recursos

- [X] Aplicação base
- [X] Database
- [ ] Logging
- [X] Avisos
- [X] Tarefas
- [ ] Estatisticas
- [X] Autenticação
- [ ] Permissões
X - Completo, P - Parcial
### Pre-requisitos

Antes de começar, você vai precisar ter instalado em sua máquina as seguintes ferramentas:
[Git](https://git-scm.com), [Python](https://python.org), [Taskfile](https://taskfile.dev/)

Além disto é bom ter um editor para trabalhar com o código como
[VSCode](https://code.visualstudio.com/), [Kate](https://kate-editor.org/)

## Utilizando este template

Clonar este repositório

Renomear o nome do projeto

Acessar o diretório da aplicação

```bash
cd <Nome do projeto/aplicação>
```

Executar o comando

```bash
task init
```

### Dependencias

Instalar o Ambiente virtual python VirtualEnv

```bash
python -m venv .venv --upgrade-deps
```

Habilitar o ambiente virtual python

```bash
source .venv\bin\activate
```

Instalar as dependências do projeto:

```bash
task install
```

Instalar as dependências de desenvolvimento do projeto:

```bash
task install-dev
```

Instalar as dependências de desenvolvimento do projeto:

```bash
task install-dev
```

Instalar as dependências de documentacao do projeto:

```bash
task install-docs
```

Instalar as dependências de verificação/formatação do código do projeto:

```bash
task install-lint
```

Instalar as dependências de testes do projeto:

```bash
task install-test
```

Instalar todas as dependências de desenvolvimento e execução do projeto:

```bash
task install-all
```

#### Gerar Secret Key

Para gerar o secret key da aplicação usando python execute:

```python
import secrets
secrets.token_urlsafe(32)
```

Copiar o arquivo ex.secrets.toml para .secrets.toml.  

Este arquivo deve ser adicionado em seu arquivo .gitignore, pois não deve ser  carregado no repositório, por conter informações privadas, como senhas e tokens.
Inserir a chave gerada no arquivo .secrets.toml

### Verificação de segredos (antes de commitar)

1. Instale pre-commit: `pip install pre-commit`
2. Ative o hook: `pre-commit install`
3. Execute manualmente: `pre-commit run --all-files`
4. Verifique com script: `./scripts/check-secrets.sh`
5. Use o task helper: `task check-secrets`

> Importante: não comite `.secrets.toml` ou `.secrets.database.toml`.

### Banco de Dados

#### Inicializar o banco de dados

Suba o Postgres:

```bash
docker compose -f docker-compose-postgres.yml up -d
```

Garanta que o banco usado no ambiente Dynaconf exista e combine com as credenciais:

```toml
# .secrets.database.toml
[development]
database = {driver = "postgresql+psycopg", host = "localhost", port = 5432, name = "fastapi_tpl_dev", user = "postgres", password = "postgres", echo = true}
```

#### Criando e aplicando Migracoes

Crie uma nova migração:

```bash
./.venv/bin/alembic revision --autogenerate -m "create avisos table"
```

Aplique a migração:

```bash
./.venv/bin/alembic upgrade head
```

### Extras

Configurações do [vscode](./vscode.md)

#### Taskfile

Listar todos os comandos disponívels via taskfile, executar o comando

```bash
task --list
```

### Tecnologias

[Dynaconf](https://www.dynaconf.com/), [Python](https://python.org/), [MkDocs](https://www.mkdocs.org/)

### Testes

Para realizar testes, alterar a constante env do arquivo settings.toml para "testing"

Para realizar os testes execute o comando:

```bash
# todos os testes
task test
# todos os testes com geração de relatório de cobertura de testes
task test-coverage
# tests marcados
# Adicionar marcação no teste e executar o comando:
task test-mark:<NOME DO MARKER>
```

Para ver o relatório de testes em html:
Abrir no navegador o arquivo index.html da pasta htmlcov.

Para selecionar testes selecionados, adicionar aos testes desejados:

```text
@pytest.mark.<mark>
```

Executar o comando:

```
task test-mark:<mark>
```

### Desenvolvimento

Para rodar o programa:

```bash
task start
```

Se quiser usar o comando `start` definido no `pyproject.toml`, instale primeiro o projeto no ambiente virtual e ative o venv:

```bash
source .venv/bin/activate
./.venv/bin/python -m pip install -e .
start
```

### Documentacao

A documentação utiliza [mkdocs](https://www.mkdocs.org/) com [material for mkdocs](https://squidfunk.github.io/mkdocs-material/), editar o arquivo [mkdocs.yml](./mkdocs.yml) para alterar as formatações e estilos.  

Para atualizar a documentação:  

Atualizar os arquivos README.md, CODE_OF_CONDUCT.md, CONTRIBUTING.md, CREDITS.md, LICENSE.txt

Rodar os comandos:

```bash
# Para copiar os arquivos necessários:
task docs-prepare
# Para inserir na documentação o relatório de testes (coverage) execute
task docs-coverage
# Para gerar a documentacao
task docs
```

Para remover todos os arquivos da pasta docs

```bash
task docs-clean
```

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
