# Makefile para o projeto_gerenciador_esd

# Variáveis
PYTHON = python manage.py

.PHONY: all runserver migrations migrate superuser test clean lint deps docs docs-open celery-worker celery-flower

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
	pytest

clean:
	@echo "Limpando arquivos temporários..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -exec rm -r {} +

lint:
	@echo "Verificando o código com pylint (certifique-se de ter um .pylintrc)..."
	python -m pylint app_esd projeto_gerenciador_esd manage.py

deps:
	@echo "Instalando dependências do projeto..."
	pip install -r requirements.txt

docs:
	@echo "Gerando a documentação com Sphinx..."
	@rm -rf docs/build
	python -m sphinx.cmd.build -b html docs/source docs/build
	@echo "Documentação gerada em docs/build/index.html"

docs-open: docs
	@echo "Abrindo a documentação no navegador..."
	@python -m webbrowser -t "file:///C:/Users/danil/OneDrive/diversos/Programacao/manage_registration/projeto_gerenciador_esd/docs/build/index.html"
#	@python -m webbrowser -t "file://$(shell pwd)/docs/build/index.html"

celery-worker:
	@echo "Iniciando o worker do Celery..."
	celery -A projeto_gerenciador_esd worker -l info

celery-flower:
	@echo "Iniciando o monitor Flower..."
	celery -A projeto_gerenciador_esd flower
