import os
from celery import Celery

# Define o módulo de configurações do Django para o Celery
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'projeto_gerenciador_esd.settings')

app = Celery('projeto_gerenciador_esd')

# Usa as configurações do Django para configurar o Celery.
# O namespace='CELERY' significa que todas as configurações do Celery devem começar com CELERY_
app.config_from_object('django.conf:settings', namespace='CELERY')

# Carrega automaticamente os arquivos tasks.py de todos os apps registrados no Django
app.autodiscover_tasks()

@app.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')

