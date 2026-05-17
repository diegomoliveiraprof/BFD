from django.db import models

class Participante(models.Model):
    nome = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    celular = models.CharField(max_length=20, blank=True)
    tipo = models.CharField(max_length=50)  # estudante, palestrante etc.

    def __str__(self):
        return self.nome


class Evento(models.Model):
    nome = models.CharField(max_length=200)
    descricao = models.TextField()
    data_inicio = models.DateTimeField()
    data_fim = models.DateTimeField()
    local = models.CharField(max_length=200)
    participantes = models.ManyToManyField(Participante, related_name="eventos")

    def __str__(self):
        return self.nome


class Atividade(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField()
    horario_inicio = models.DateTimeField()
    horario_fim = models.DateTimeField()
    tipo = models.CharField(max_length=50)  # workshop, palestra etc.
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name="atividades")
    responsavel = models.ForeignKey(Participante, on_delete=models.SET_NULL, null=True, related_name="atividades_responsaveis")

    def __str__(self):
        return self.titulo
