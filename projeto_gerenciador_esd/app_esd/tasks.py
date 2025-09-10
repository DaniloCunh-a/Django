from celery import shared_task
import requests
from .models import Equipamento

# URL de exemplo para onde o webhook será enviado.
# Você pode gerar uma URL de teste em https://webhook.site/
#WEBHOOK_URL = "https://webhook.site/f029887e-8b4c-4aa3-a796-5ee8aa511d69"
from django.conf import settings
import logging

@shared_task
def enviar_notificacao_webhook(equipamento_id):
    """
    Busca um equipamento e envia seus dados para uma URL de webhook.
    """
    try:
        equipamento = Equipamento.objects.get(id=equipamento_id)
        payload = {
            'id': equipamento.id,
            'nome_equipamento': equipamento.nome_equipamento,
            'numero_serie': equipamento.numero_serie,
            'data_validade': str(equipamento.data_validade),
            'status_validade': equipamento.status_validade,
        }
        # Use a URL das configurações e adicione um timeout
        response = requests.post(settings.WEBHOOK_URL, json=payload, timeout=10)
        response.raise_for_status() # Lança uma exceção para erros HTTP (4xx ou 5xx)
        return f"Webhook enviado com sucesso para o equipamento {equipamento_id}"
    except Equipamento.DoesNotExist:
        logging.warning("Equipamento com ID %s não encontrado para envio de webhook.", equipamento_id)
        return f"Erro: Equipamento com ID {equipamento_id} não encontrado."
    except requests.RequestException as e:
        logging.error("Falha ao enviar webhook para equipamento %s: %s", equipamento_id, e)
        # Você pode agendar uma nova tentativa aqui, se desejar.
        raise

