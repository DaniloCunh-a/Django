"""
URL configuration for projeto_gerenciador_esd project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app_esd import views

urlpatterns = [
    # rota, view responsável, nome de referência
    #path('admin/', admin.site.urls),
    path('admin/', admin.site.urls),
    # Rota para a página inicial com o formulário de cadastro
    path('', views.home, name='home'), 
# Rota para processar a criação do funcionário (POST)
    path('funcionarios/criar/', views.criar_funcionario, name='criar_funcionario'),

    # Rota para listar os funcionários
    path('funcionarios/', views.listar_funcionarios, name='listagem_funcionarios'),
    # Rota para deletar um funcionário
    path('funcionarios/deletar/<int:funcionario_id>/', views.deletar_funcionario, name='deletar_funcionario'),
    # --- Rotas para Equipamentos ---
    path('equipamentos/', views.listar_equipamentos, name='listar_equipamentos'),
    path('equipamentos/criar/', views.criar_equipamento, name='criar_equipamento'),
    path('equipamentos/editar/<int:equipamento_id>/', views.editar_equipamento, name='editar_equipamento'),
    path('equipamentos/deletar/<int:equipamento_id>/', views.deletar_equipamento, name='deletar_equipamento'),

]