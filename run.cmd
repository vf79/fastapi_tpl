:: Run command
:: Script para facilitar o uso de comandos repetitivos
:: Utilização no windows command ou powershell
:: Desenvolvido por Valmir França

@echo off

chcp 65001
set name="app"

if "%1"=="--build" goto build
if "%1"=="--clean" goto clean
if "%1"=="--docs" goto docs
if "%1"=="--docs-clean" goto docs-clean
if "%1"=="--docs-coverage" goto docs-coverage
if "%1"=="--docs-prepare" goto docs-prepare
if "%1"=="--formate" goto formate
if "%1"=="--help" goto help
if "%1"=="--install" goto install
if "%1"=="--install-all" goto install-all
if "%1"=="--install-dev" goto install-dev
if "%1"=="--install-docs" goto install-docs
if "%1"=="--install-lint" goto install-lint
if "%1"=="--install-test" goto install-test
if "%1"=="--lint" goto lint
if "%1"=="--remove-all" goto remove-all
if "%1"=="--test" goto test
if "%1"=="--test-debug" goto test-debug
if "%1"=="--test-run" goto test-run
if "%1"=="--virtualenv" goto virtualenv

goto help

:: 01
:build
    echo "Gerando arquivos de distribuição"
    python -m pip install --upgrade build

goto end

:: 02
:clean
    echo "Excluindo arquivos e diretorios desnecessários."
    set list-dirs=*.egg-info __pycache__ .pytest_cache
    set list-dirs2=build site htmlcov
    set list_files=*.pyc .coverage *.log coverage.xml
    for /r . %%f in (%list_files%) do @if exist "%%f" del "%%f"
    for /d /r . %%d in (%list-dirs%) do @if exist "%%d" rd /s /q "%%d"
    for /d %%d in (%list-dirs2%) do @if exist "%%d" rd /s /q "%%d"

goto end

:: 03
:docs
    echo "Mkdocs criando arquivos de documentação..."
    mkdocs build --clean

goto end

:: 04
:docs-clean
    echo "Removendo todos os arquivos da pasta docs..."
    set list-dirs=htmlcov
    set list_files=*.*
    for /d /r docs %%d in (%list-dirs%) do @if exist "%%d" rd /s /q "%%d"
    for /r docs %%f in (%list_files%) do @if exist "%%f" del "%%f"

goto end

:: 05
:docs-coverage
    echo "Copiando arquivos de relatório de testes (coverage)..."
    xcopy /e /i .\htmlcov\ .\docs\htmlcov

goto end

:: 06
:docs-prepare
    echo "Copiando arquivos de documentação..."
    copy .\CREDITS.md .\docs\credits.md
    copy .\CODE_OF_CONDUCT.md .\docs\code_of_conduct.md
    copy .\CONTRIBUTING.md .\docs\contributing.md
    copy .\LICENSE.txt .\docs\license.txt
    copy .\mkdocs.yml .\docs\mkdocs.yml
    copy .\README.md .\docs\index.md

goto end

:: 07
:formate
    echo "Formatando o código."
    isort .
    black -l 79 .

goto end

:: 08
:help
    echo "*********************************************************************"
    echo "Utilize .\run.cmd --<parametro>"
    echo "Parâmetros":
    echo "---------------------------------------------------------------------"
    echo "build - Gera arquivos de distribuição."
    echo "clean - Remove arquivos e diretórios desnecessários."
    echo "docs - Cria a documentação com mkdocs."
    echo "docs-clea - Remove todos os arquivos e diretórios da pasta docs."
    echo "docs-coverage - Copia os arquivos de cobertura de testes (coverage)."
    echo "docs-prepare - Copia os arquivos necessários para a pasta docs."
    echo "formate - Formata o codigo usando isort e black."
    echo "help - Exibe instruções de uso do script."
    echo "install - Instala dependências do projeto."
    echo "install-all - Instala todas as dependencias do projeto."
    echo "install-dev - Instala dependências de desenvolvimento do projeto."
    echo "install-docs - Instala dependências de documentação do projeto."
    echo "install-lint - Instala dependências de linter do projeto."
    echo "install-test - Instala dependências de teste do projeto."
    echo "lint - Verifica a qualidade do código."
    echo "remove-all - Remove todos os pacotes do virtualenv"
    echo "test - Executa testes do codigo."
    echo "test-debug - Executa testes com debug"
    echo "test-run <mark> - Executa testes com mark run"
    echo "virtualenv - Cria a virtualenv do python"
    echo "*********************************************************************"

goto end

:: 09
:install
    echo "Instalando dependências do projeto."
    python -m pip install .

goto end

:: 10
:install-all
    echo "Instalando todas as dependências necessárias e opcionais."
    echo "Utilizadas no desenvolvimento."
    python -m pip install -e .[dev,docs,lint,test]

goto end

:: 11
:install-dev
    echo "Instalando dependências de desenvolvimento do projeto."
    python -m pip install -e .[dev]

goto end

:: 12
:install-docs
    echo "Instalando dependências de documentação do projeto."
    python -m pip install -e .[docs]

goto end

:: 13
:install-lint
    echo "Instalando dependências de linter do projeto."
    python -m pip install -e .[lint]

goto end

:: 14
:install-test
    echo "Instalando dependências de testes do projeto."
    python -m pip install -e .[test]

goto end

:: 15
:lint
    echo "Verificando qualidade do código."
    python -m flake8

goto end

:: 16
:remove-all
    echo "Removendo todos os pacotes do virtual environment."
    python -m pip freeze > removed.txt
    python -m pip uninstall -r removed.txt

goto end

:: 17
:test
    echo "Executando testes."
    ::pytest tests\ -vv --cov=%name%
    pytest tests\ -vv -n 2 -s --cov=%name%
    coverage xml
    coverage html

goto end

:: 18
:test-debug
    echo "Executando testes com debug..."
    pytest -vv --pdb --pdbcls=IPython.terminal.debugger:Pdb -s

goto end

:: 19
:test-run
    echo "Executando testes selecionados..."
    if [%2]==[] goto test
    pytest -vv -n 4 -s -m "%2" --cov=%name%
    :: coverage xml
    coverage html

goto end

:: 20
:virtualenv
    echo "Instalando virtualenv..."
    if exist .\.venv\ (
        echo "A virtual env já está instalada."
    ) else (
        python -m venv .venv --upgrade-deps
    )

goto end

:end
    echo "Script finalizado"
