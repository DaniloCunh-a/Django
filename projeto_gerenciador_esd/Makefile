# Makefile para o projeto_gerenciador_esd

# Variáveis
PYTHON = python3 manage.py

.PHONY: all runserver migrations migrate superuser test clean lint format deps fresh-db

all: runserver

runserver:
	@echo "Iniciando o servidor de desenvolvimento..."
	$(PYTHON) runserver

migrations:
	@echo "Criando migrações do banco de dados..."
	$(PYTHON) makemigrations

migrate:
	@echo "Aplicando migrações do banco de dados..."
	$(PYTHON) migrate

superuser:
	@echo "Criando um superusuário..."
	$(PYTHON) createsuperuser

test:
	@echo "Executando os testes..."
	$(PYTHON) test

clean:
	@echo "Limpando arquivos temporários..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -exec rm -r {} +

lint:
	@echo "Verificando o código com pylint (certifique-se de ter um .pylintrc)..."
	python3 -m pylint --rcfile=.pylintrc **/*.py

deps:
	@echo "Instalando dependências do projeto..."
	pip3 install -r requirements.txt