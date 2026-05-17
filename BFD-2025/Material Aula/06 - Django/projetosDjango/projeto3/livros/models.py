from django.db import models

class Autor(models.Model):
    nome = models.CharField(max_length=255)

    def __str__(self):
        return self.nome

class Livro(models.Model):
    titulo = models.CharField(max_length=255)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)
    isbn = models.CharField(max_length=20)
    paginas = models.PositiveIntegerField()
    ano = models.PositiveIntegerField()

    def __str__(self):
        return self.titulo