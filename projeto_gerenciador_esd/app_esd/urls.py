from django.urls import path
from . import views

urlpatterns = [
    # A view 'home' agora está em app_esd, então a rota principal aponta para ela.
    path('', views.home, name='home'),

    # URLs para Funcionários
    path('funcionarios/criar/', views.criar_funcionario, name='criar_funcionario'),
    path('funcionarios/', views.listar_funcionarios, name='listagem_funcionarios'),
    path('funcionarios/deletar/<int:funcionario_id>/', views.deletar_funcionario, name='deletar_funcionario'),

    # URLs para Equipamentos
    path('equipamentos/', views.listar_equipamentos, name='listar_equipamentos'),
    path('equipamentos/criar/', views.criar_equipamento, name='criar_equipamento'),
    path('equipamentos/editar/<int:equipamento_id>/', views.editar_equipamento, name='editar_equipamento'),
    path('equipamentos/deletar/<int:equipamento_id>/', views.deletar_equipamento, name='deletar_equipamento'),
]