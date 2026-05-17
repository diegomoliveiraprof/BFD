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
    lider = models.OneToOneField(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="lidera_equipe"
    )

    def __str__(self):
        return f"{self.nome} ({self.projeto.titulo})"


class ParticipacaoProjeto(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    # Agora projeto pode ser nulo e será herdado da equipe se não informado
    projeto = models.ForeignKey(
        Projeto,
        on_delete=models.CASCADE,
        related_name="participacoes",
        null=True,
        blank=True
    )
    equipe = models.ForeignKey(
        Equipe,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="participacoes"
    )
    papel = models.CharField(max_length=100, null=True, blank=True)

    def save(self, *args, **kwargs):
        # Se não foi informado projeto, mas há equipe vinculada, herda o projeto da equipe
        if self.equipe and not self.projeto:
            self.projeto = self.equipe.projeto
        super().save(*args, **kwargs)

    def __str__(self):
        projeto_titulo = self.projeto.titulo if self.projeto else "sem projeto"
        return f"{self.usuario.username} em {projeto_titulo} ({self.papel})"



"""Relacionamentos
Projeto ↔ Equipe → 1:N (um projeto tem várias equipes).

Equipe ↔ Líder → 1:1 (cada equipe tem um líder único).

Projeto ↔ Participação → N:N (usuários participam de projetos via ParticipacaoProjeto).

Equipe ↔ Participação → 1:N (uma equipe tem várias participações)."""