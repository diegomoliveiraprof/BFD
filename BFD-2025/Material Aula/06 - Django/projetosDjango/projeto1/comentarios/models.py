from django.db import models

# Create your models here.
class Comentario(models.Model):
    autor = models.CharField(max_length=100)
    texto = models.TextField()
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.autor}: {self.texto[:30]}" #[:30] é para não mostrar o comentário completo.