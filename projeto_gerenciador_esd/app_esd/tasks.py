from celery import shared_task
import requests
from .models import Equipamento

# URL de exemplo para onde o webhook será enviado.
# Você pode gerar uma URL de teste em https://webhook.site/
WEBHOOK_URL = "https://webhook.site/f029887e-8b4c-4aa3-a796-5ee8aa511d69"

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
        requests.post(WEBHOOK_URL, json=payload)
        return f"Webhook enviado com sucesso para o equipamento {equipamento_id}"
    except Equipamento.DoesNotExist:
        return f"Erro: Equipamento com ID {equipamento_id} não encontrado."

