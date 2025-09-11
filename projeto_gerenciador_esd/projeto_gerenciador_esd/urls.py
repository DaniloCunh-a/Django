"""
URL configuration for projeto_gerenciador_esd project.
"""
from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.views.static import serve
import os

urlpatterns = [
    path('admin/', admin.site.urls),
    # Inclui as URLs da sua aplicação app_esd
    path('', include('app_esd.urls')),
]

# --- SERVIR DOCUMENTAÇÃO EM AMBIENTE DE DESENVOLVIMENTO ---
# ATENÇÃO: Esta configuração é apenas para desenvolvimento e não deve ser
# usada em produção.
if settings.DEBUG:
    # Caminho para a pasta onde a documentação do Sphinx foi gerada
    docs_build_path = os.path.join(settings.BASE_DIR, 'docs', 'build')

    urlpatterns += [
        # Rota para servir os arquivos da documentação
        re_path(
            r'^docs/build/(?P<path>.*)$',
            serve,
            {'document_root': docs_build_path}
        ),
    ]