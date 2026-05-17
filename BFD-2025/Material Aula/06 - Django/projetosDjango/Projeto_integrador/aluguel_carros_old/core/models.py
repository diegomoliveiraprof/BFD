# core/models.py
from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class PerfilCliente(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    cnh = models.CharField(max_length=20)
    telefone = models.CharField(max_length=15)
    endereco = models.TextField()

    def __str__(self):
        return self.user.username


class Carro(models.Model):
    STATUS_CHOICES = [
        ("disponível", "Disponível"),
        ("alugado", "Alugado"),
        ("manutenção", "Em manutenção"),  # opcional
    ]

    modelo = models.CharField(max_length=100)
    placa = models.CharField(max_length=10, unique=True)
    ano = models.IntegerField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="disponível"
    )

    def __str__(self):
        return f"{self.modelo} - {self.placa}"


class Aluguel(models.Model):
    perfil_cliente = models.ForeignKey(
        PerfilCliente,
        on_delete=models.CASCADE,
        related_name="alugueis"
    )
    carro = models.ForeignKey(
        Carro,
        on_delete=models.CASCADE,
        related_name="alugueis"
    )
    funcionario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="alugueis_registrados"
    )
    data_inicio = models.DateField()
    data_fim = models.DateField()
    valor = models.DecimalField(max_digits=10, decimal_places=2)

    def clean(self):
        # validação antes de salvar
        if self.carro.status != "disponível":
            raise ValidationError("Este carro não está disponível para aluguel.")

    def save(self, *args, **kwargs):
        # chama validação
        self.clean()
        super().save(*args, **kwargs)
        # após salvar, marca carro como alugado
        if self.carro.status == "disponível":
            self.carro.status = "alugado"
            self.carro.save()

    def devolver(self):
        # método para devolução
        self.carro.status = "disponível"
        self.carro.save()

    def __str__(self):
        return f"{self.perfil_cliente} alugou {self.carro}"

