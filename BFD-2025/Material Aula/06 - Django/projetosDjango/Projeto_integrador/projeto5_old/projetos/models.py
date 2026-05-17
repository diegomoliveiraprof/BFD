# projetos/models.py
from django.db import models
from django.contrib.auth.models import User

class Projeto(models.Model):
    STATUS_CHOICES = [
        ('planejado', 'Planejado'),
        ('andamento', 'Em andamento'),
        ('concluido', 'Concluído'),
    ]
    titulo = models.CharField(max_length=200)
    descricao = models.TextField()
    cliente = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planejado')
    data_inicio = models.DateField()
    data_fim_prevista = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.titulo


class Equipe(models.Model):
    nome = models.CharField(max_length=200)
    descricao = models.TextField()
    projeto = models.ForeignKey(Projeto, on_delete=models.CASCADE, related_name="equipes")
    lider = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.nome} ({self.projeto.titulo})"


class ParticipacaoProjeto(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    projeto = models.ForeignKey(Projeto, on_delete=models.CASCADE, related_name="participacoes")
    equipe = models.ForeignKey(Equipe, on_delete=models.SET_NULL, null=True, blank=True, related_name="participacoes")
    papel = models.CharField(max_length=100, null=True, blank=True)  # ex.: backend, frontend

    def __str__(self):
        return f"{self.usuario.username} em {self.projeto.titulo} ({self.papel})"
