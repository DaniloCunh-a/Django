from django.db import models
from django.utils import timezone
from django.contrib.auth.hashers import make_password, check_password

class Funcionario(models.Model):
    nome = models.CharField(max_length=255)
    email = models.EmailField(max_length=255, unique=True)
    senha_hash = models.CharField(max_length=128)
    
    def set_password(self, raw_password):
        self.senha_hash = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.senha_hash)

    def __str__(self):
        return self.nome

class Equipamento(models.Model):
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
        """Updates the status based on the validity date."""
        if self.data_validade < timezone.now().date():
            self.status_validade = 'Expirado'
        else:
            self.status_validade = 'Válido'
        # self.save(update_fields=['status_validade']) # Removido para evitar efeitos colaterais. A chamada deve ser responsável por salvar.
class EquipamentoFuncionario(models.Model):
    funcionario = models.ForeignKey('Funcionario', on_delete=models.CASCADE)
    equipamento = models.ForeignKey('Equipamento', on_delete=models.CASCADE)
    data_associacao = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('funcionario', 'equipamento')
        verbose_name = "Associação Equipamento-Funcionário"
        verbose_name_plural = "Associações Equipamento-Funcionário"

    def __str__(self):
        return f"{self.funcionario.nome} - {self.equipamento.nome_equipamento}"

