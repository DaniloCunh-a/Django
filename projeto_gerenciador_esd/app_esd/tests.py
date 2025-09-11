import datetime
from django.test import Client
from django.urls import reverse
from django.utils import timezone

# Pytest usa marcadores para lidar com o acesso ao banco de dados.
import pytest
from pytest_django.asserts import assertContains, assertTemplateUsed
from .models import Funcionario, Equipamento

# Create your tests here.

@pytest.mark.django_db
class TestFuncionarioModel:
    def test_create_funcionario_and_check_password(self):
        """Testa a criação de um funcionário e a verificação da senha."""
        raw_password = "test_password123"
        funcionario = Funcionario.objects.create(
            nome="Test User",
            email="test@example.com"
        )
        funcionario.set_password(raw_password)
        funcionario.save()

        assert Funcionario.objects.count() == 1
        assert funcionario.check_password(raw_password) is True
        assert funcionario.check_password("wrong_password") is False

@pytest.mark.django_db
class TestEquipamentoModel:
    def test_update_status_valido(self):
        """Testa se o status do equipamento é atualizado para 'Válido'."""
        valid_date = timezone.now().date() + datetime.timedelta(days=10)
        equipamento = Equipamento.objects.create(
            nome_equipamento="Laptop Test",
            numero_serie="SN12345VALID",
            data_validade=valid_date
        )
        equipamento.update_status()
        assert equipamento.status_validade == 'Válido'

    def test_update_status_expirado(self):
        """Testa se o status do equipamento é atualizado para 'Expirado'."""
        expired_date = timezone.now().date() - datetime.timedelta(days=1)
        equipamento = Equipamento.objects.create(
            nome_equipamento="Mouse Test",
            numero_serie="SN54321EXPIRED",
            data_validade=expired_date
        )
        equipamento.update_status()
        assert equipamento.status_validade == 'Expirado'

@pytest.mark.django_db
class TestViews:
    """
    Testes para as views, usando fixtures do pytest em vez de setUp da TestCase.
    Isso torna os testes mais modulares e reutilizáveis.
    """
    @pytest.fixture
    def client(self):
        """Fixture para o cliente de teste do Django."""
        return Client()

    @pytest.fixture
    def equipamento_exemplo(self):
        """Fixture para criar um equipamento de teste."""
        return Equipamento.objects.create(
            nome_equipamento="Projector",
            numero_serie="PROJ987",
            data_validade=timezone.now().date() + datetime.timedelta(days=30)
        )

    @pytest.fixture
    def funcionario_exemplo(self):
        """Fixture para criar um funcionário de teste."""
        return Funcionario.objects.create(nome="John Doe", email="john@doe.com")
    def test_listar_equipamentos_view(self, client, _equipamento_exemplo):
        """Testa se a view de listagem de equipamentos funciona."""
        url = reverse('listar_equipamentos')
        response = client.get(url)
        assert response.status_code == 200
        assertContains(response, "Projector")
        assertTemplateUsed(response, 'equipamentos/listar_equipamentos.html')

    def test_listar_funcionarios_view(self, client, _funcionario_exemplo):
        """Testa se a view de listagem de funcionários funciona."""
        url = reverse('listagem_funcionarios')
        response = client.get(url)
        assert response.status_code == 200
        assertContains(response, "John Doe")
        assertTemplateUsed(response, 'funcionarios/listagem.html')

    def test_criar_funcionario_view(self, client):
        """Testa a criação de um funcionário através da view e do POST."""
        url = reverse('criar_funcionario')
        data = {
            'nome': 'Novo Funcionario Teste',
            'email': 'novo@teste.com',
            'senha': 'umasenhaforte'
        }
        response = client.post(url, data)

        # 1. Verifica se o POST redirecionou para a página de listagem
        assert response.status_code == 302
        assert response.url == reverse('listagem_funcionarios')

        # 2. Verifica se o funcionário foi realmente criado no banco de dados
        assert Funcionario.objects.filter(email='novo@teste.com').exists()
        