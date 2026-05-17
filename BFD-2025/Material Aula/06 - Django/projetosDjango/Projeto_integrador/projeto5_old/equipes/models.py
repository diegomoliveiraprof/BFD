# equipes/models.py
from django.db import models
from django.contrib.auth.models import User
from projetos.models import Projeto

class Equipe(models.Model):
    nome = models.CharField(max_length=200)
    descricao = models.TextField()
    projeto = models.ForeignKey(Projeto, on_delete=models.CASCADE, related_name="equipes")
    lider = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="lidera_equipe")
    membros = models.ManyToManyField(User, related_name="equipes")
