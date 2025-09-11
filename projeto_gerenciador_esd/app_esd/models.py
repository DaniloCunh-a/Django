from django.db import models
from django.utils import timezone
from django.contrib.auth.hashers import make_password, check_password

class Funcionario(models.Model):
    """
    Representa um funcionário da empresa.
    """
    nome = models.CharField(max_length=255)
    email = models.EmailField(max_length=255, unique=True)
    senha_hash = models.CharField(max_length=128)

    def set_password(self, raw_password):
        """
        Define e hasheia a senha do funcionário.

        Args:
            raw_password (str): A senha em texto plano.
        """
        self.senha_hash = make_password(raw_password)

    def check_password(self, raw_password):
        """
        Verifica se a senha fornecida corresponde ao hash armazenado.

        Args:
            raw_password (str): A senha em texto plano para verificação.

        Returns:
            bool: True se a senha for válida, False caso contrário.
        """
        return check_password(raw_password, self.senha_hash)

    def __str__(self):
        return self.nome

class Equipamento(models.Model):
    """
    Representa um equipamento que precisa ser gerenciado.
    """
    STATUS_CHOICES = [
        ('Válido', 'Válido'),
        ('Expirado', 'Expirado'),
        ('Pendente', 'Pendente'),
    ]
    nome_equipamento = models.CharField(max_length=255)
    numero_serie = models.CharField(max_length=255, unique=True)
    data_validade = models.DateField()
    status_validade = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Pendente')
    data_registro = models.DateTimeField(auto_now_add=True)
    funcionarios = models.ManyToManyField(
        'Funcionario',
        through='EquipamentoFuncionario',
        related_name='equipamentos'
    )

    def __str__(self):
        return f"{self.nome_equipamento} ({self.numero_serie})"

    def update_status(self):
        """
        Atualiza o status do equipamento com base na data de validade.

        Compara a `data_validade` com a data atual para definir o status como 'Válido' ou 'Expirado'.
        """
        if self.data_validade < timezone.now().date():
            self.status_validade = 'Expirado'
        else:
            self.status_validade = 'Válido'
        # self.save(update_fields=['status_validade'])
        # Removido para evitar efeitos colaterais. A chamada deve ser responsável por salvar.
class EquipamentoFuncionario(models.Model):
    """
    Modelo de junção (through model) para a relação Many-to-Many
    entre Funcionario e Equipamento.

    Armazena metadados sobre a associação, como a data em que foi criada.
    """
    funcionario = models.ForeignKey('Funcionario', on_delete=models.CASCADE)
    equipamento = models.ForeignKey('Equipamento', on_delete=models.CASCADE)
    data_associacao = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('funcionario', 'equipamento')
        verbose_name = "Associação Equipamento-Funcionário"
        verbose_name_plural = "Associações Equipamento-Funcionário"

    def __str__(self):
        return f"{self.funcionario.nome} - {self.equipamento.nome_equipamento}"
