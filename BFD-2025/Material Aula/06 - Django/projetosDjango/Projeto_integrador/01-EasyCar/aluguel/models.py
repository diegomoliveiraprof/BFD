# aluguel/models.py

from django.db import models
from django.contrib.auth.models import User

# Perfil do cliente (dados extras do User)
class PerfilCliente(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)  # 1:1 com User
    cnh = models.CharField(max_length=15, unique=True)  # CNH única
    telefone = models.CharField(max_length=15)          # Telefone
    endereco = models.TextField()                       # Endereço

    def __str__(self):
        return self.user.username


# Carro disponível para aluguel
class Carro(models.Model):
    STATUS_CHOICES = (
        ('disponivel', 'Disponível'),
        ('alugado', 'Alugado'),
        ('manutencao', 'Em Manutenção'),
    )

    modelo = models.CharField(max_length=100)            # Modelo
    placa = models.CharField(max_length=8, unique=True)  # Placa única
    ano = models.IntegerField()                          # Ano
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='disponivel')  # Status

    def __str__(self):
        return f"{self.modelo} ({self.placa})"

    class Meta:
        verbose_name_plural = "Carros"


# Registro de um aluguel (cliente, carro, funcionário, datas e valor)
class Aluguel(models.Model):
    perfil_cliente = models.ForeignKey(PerfilCliente, on_delete=models.PROTECT, related_name='alugueis')  # Cliente
    carro = models.ForeignKey(Carro, on_delete=models.PROTECT, related_name='alugueis')                  # Carro
    funcionario = models.ForeignKey(User, on_delete=models.PROTECT, related_name='alugueis_registrados') # Funcionário
    data_inicio = models.DateField()  # Início
    data_fim = models.DateField()     # Fim
    valor = models.DecimalField(max_digits=8, decimal_places=2)  # Valor total

    def __str__(self):
        return f"Aluguel {self.id} - Cliente: {self.perfil_cliente.user.username}, Carro: {self.carro.placa}"

    class Meta:
        verbose_name_plural = "Alugueis"