# Gerenciador de Funcionários e Equipamentos com Webhooks

Este é um projeto Django para gerenciar o cadastro (CRUD) de funcionários e equipamentos. Uma de suas principais características é o uso de Webhooks assíncronos para notificar sistemas externos sobre a criação ou atualização de equipamentos.

A arquitetura utiliza **Celery** para o processamento de tarefas em segundo plano e **Flower** para o monitoramento dessas tarefas, garantindo que a aplicação permaneça ágil e responsiva.

## Funcionalidades

- CRUD completo para Funcionários.
- CRUD completo para Equipamentos.
- Geração de hash para senhas de funcionários.
- Atualização automática do status de validade dos equipamentos.
- **Webhooks Assíncronos**: Envia uma notificação para uma URL externa sempre que um equipamento é criado ou atualizado, sem bloquear a resposta ao usuário.
- **Monitoramento de Tarefas**: Interface web com o Flower para visualizar o status das tarefas em segundo plano.
- **Documentação Automatizada**: Geração de documentação do código-fonte com Sphinx.

## Pré-requisitos

Antes de começar, garanta que você tenha os seguintes softwares instalados em sua máquina:
- Python 3.8+
- Pip (gerenciador de pacotes do Python)
- Make (para usar os atalhos do `Makefile`)
- Redis Server

```bash
# Em sistemas Debian/Ubuntu, você pode instalar o Redis com:
sudo apt-get update
sudo apt-get install redis-server
```

## Instalação e Configuração

1.  **Clone o repositório:**
    ```bash
    git clone <url-do-seu-repositorio>
    cd projeto_gerenciador_esd
    ```

2.  **Crie e ative um ambiente virtual (recomendado):**
    ```bash
    python3 -m venv venv
    ```

    - **No Windows (Git Bash):**
      ```bash
      source venv/Scripts/activate
      ```
    - **No Linux ou macOS:**
      ```bash
      source venv/bin/activate
      ```

3.  **Instale as dependências:**
    O comando a seguir instalará todas as bibliotecas necessárias listadas no `requirements.txt`.
    ```bash
    make deps
    ```

4.  **Configure a URL do Webhook:**
    Abra o arquivo `app_esd/tasks.py` e substitua a URL na variável `WEBHOOK_URL` por uma URL de sua escolha (você pode usar Webhook.site para testes).

5.  **Aplique as migrações do banco de dados:**
    ```bash
    make migrate
    ```
    *Se for a primeira vez ou se você alterou os models, pode ser necessário rodar `make migrations` antes.*

6.  **Crie um superusuário para acessar o painel de administração:**
    ```bash
    make superuser
    ```

## Executando a Aplicação

Para rodar o projeto completo, você precisará de **3 terminais** abertos no diretório raiz do projeto, com o ambiente virtual ativado.

**Terminal 1: Iniciar o Servidor Django**
```bash
make runserver
```
A aplicação estará disponível em `http://127.0.0.1:8000/`.

**Terminal 2: Iniciar o Worker do Celery**
Este processo ficará responsável por executar as tarefas da fila (como enviar os webhooks).
```bash
celery -A projeto_gerenciador_esd worker -l info
```

**Terminal 3: Iniciar o Monitor Flower**
Este processo inicia a interface web para monitorar o Celery.
```bash
celery -A projeto_gerenciador_esd flower
```
O painel do Flower estará disponível em `http://localhost:5555/`.

## Fluxo do Webhook Assíncrono

O diagrama abaixo ilustra como a notificação de webhook é processada de forma assíncrona, sem impactar a experiência do usuário.

```mermaid
sequenceDiagram
    participant User as Usuário
    participant DjangoView as View (Django)
    participant Database as Banco de Dados
    participant RedisQueue as Fila (Redis)
    participant CeleryWorker as Worker (Celery)
    participant ExternalService as Serviço Externo

    User->>+DjangoView: Envia formulário (Criar/Editar Equipamento)
    DjangoView->>+Database: Salva/Atualiza dados do equipamento
    Database-->>-DjangoView: Confirmação de escrita
    DjangoView->>+RedisQueue: Adiciona tarefa `enviar_notificacao_webhook.delay()`
    DjangoView-->>-User: Responde imediatamente (HTTP Redirect)

    Note right of CeleryWorker: Processamento em segundo plano
    CeleryWorker->>+RedisQueue: Pega a tarefa da fila
    RedisQueue-->>-CeleryWorker: Entrega a tarefa com o ID do equipamento
    CeleryWorker->>+Database: Busca os detalhes do equipamento
    Database-->>-CeleryWorker: Retorna os dados
    CeleryWorker->>+ExternalService: Envia notificação (POST Request)
    ExternalService-->>-CeleryWorker: Confirma recebimento (HTTP 200)
```
