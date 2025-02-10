# Makefile for automating repetitive tasks
# Developed by Valmir França

.PHONY: all build clean docs docs-clean docs-coverage docs-prepare format \
		help install install-all install-dev install-docs install-lint \
		install-test lint remove-all test test-debug test-run virtualenv

# 01
all: help

# 02
build:
	@echo "Generating distribution files..."
	@./.venv/bin/python -m pip install --upgrade build

# 03
clean:
	@echo "Removing unnecessary files and directories..."
	@find . -type f -name '*.pyc' -delete
	@find . -type d -name '__pycache__' -exec rm -rf {} +
	@find . -type d -name '*.egg-info' -exec rm -rf {} +
	@rm -rf build site htmlcov .pytest_cache
	@rm -f .coverage *.log coverage.xml

# 04
docs:
	@echo "Building documentation with MkDocs..."
	@./.venv/bin/python -m mkdocs build --clean

# 05
docs-clean:
	@echo "Deleting all files in the docs directory..."
	@rm -rf docs/*

# 06
docs-coverage:
	@echo "Copying test coverage reports to docs..."
	@cp -r htmlcov/ docs/htmlcov/

# 07
docs-prepare:
	@echo "Copying documentation files..."
	@cp CREDITS.md docs/credits.md
	@cp CODE_OF_CONDUCT.md docs/code_of_conduct.md
	@cp CONTRIBUTING.md docs/contributing.md
	@cp LICENSE.txt docs/license.txt
	@cp mkdocs.yml docs/mkdocs.yml
	@cp README.md docs/index.md

# 08
format:
	@echo "Formatting code with isort and black..."
	@@./.venv/bin/python -m isort .
	@@./.venv/bin/python -m black -l 79 .

# 09
help:
	@echo "*********************************************************************"
	@echo "Use 'make <target>' where <target> is one of:"
	@echo "---------------------------------------------------------------------"
	@echo "build			 - Generate distribution files."
	@echo "clean			 - Remove unnecessary files and directories."
	@echo "docs			  - Build documentation with MkDocs."
	@echo "docs-clean		- Delete all files in the docs directory."
	@echo "docs-coverage	 - Copy test coverage reports to docs."
	@echo "docs-prepare	  - Copy necessary files to the docs directory."
	@echo "format			- Format code using isort and black."
	@echo "help			  - Display this help message."
	@echo "install		   - Install project dependencies."
	@echo "install-all	   - Install all project dependencies."
	@echo "install-dev	   - Install development dependencies."
	@echo "install-docs	  - Install documentation dependencies."
	@echo "install-lint	  - Install linter dependencies."
	@echo "install-test	  - Install test dependencies."
	@echo "lint			  - Check code quality with flake8."
	@echo "remove-all		- Remove all packages from the virtual environment."
	@echo "test			  - Run code tests."
	@echo "test-debug		- Run tests with debug."
	@echo "test-run mark=<mark> - Run tests with specific marker."
	@echo "virtualenv		- Create the Python virtual environment."
	@echo "*********************************************************************"

# 10
install:
	@echo "Installing project dependencies..."
	@python -m pip install .

# 11
install-all:
	@echo "Installing all necessary and optional dependencies..."
	@python -m pip install -e .[dev,docs,lint,test]

# 12
install-dev:
	@echo "Installing development dependencies..."
	@python -m pip install -e .[dev]

# 13
install-docs:
	@echo "Installing documentation dependencies..."
	@python -m pip install -e .[docs]

# 14
install-lint:
	@echo "Installing linter dependencies..."
	@python -m pip install -e .[lint]

# 15
install-test:
	@echo "Installing test dependencies..."
	@python -m pip install -e .[test]

# 16
lint:
	@echo "Checking code quality with flake8..."
	@python -m pflake8

# 17
remove-all:
	@echo "Removing all packages from the virtual environment..."
	@./.venv/bin/python -m pip freeze > removed.txt
	@./.venv/bin/python -m pip uninstall -y -r removed.txt
	@rm removed.txt

# 18
test:
	@echo "Running tests..."
	@./.venv/bin/python -m pytest tests/ -vv -n 0 -s --cov=.
	@./.venv/bin/python -m coverage xml
	@./.venv/bin/python -m coverage html

# 19
test-debug:
	@echo "Running tests with debug..."
	@./.venv/bin/python -m pytest -vv --pdb --pdbcls=IPython.terminal.debugger:Pdb -s

# 20
test-run:
	@echo "Running selected tests..."
	@if [ -z "$(mark)" ]; then \
		echo "No mark specified";\
	else \
		echo "Running tests with mark: $(mark)"; \
		./.venv/bin/python -m pytest -vv -n 2 -s -m "$(mark)" --cov=.; \
		coverage html; \
	fi

# 21
virtualenv:
	@echo "Setting up the virtual environment..."
	@if [ -d .venv ]; then \
		@echo "The virtual environment already exists."; \
	else \
		@python -m venv .venv --upgrade-deps; \
	fi
