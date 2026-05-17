from django.db import models

# Modelo que representa um autor de livros
class Autor(models.Model):
    nome = models.CharField(max_length=255, unique=True)  # nome do autor (único)

    def __str__(self):
        return self.nome  # representação em string (útil debug)

# Modelo que representa um livro
class Livro(models.Model):
    titulo = models.CharField(max_length=255)  # título do livro
    autor = models.ForeignKey(
        Autor,
        on_delete=models.CASCADE,               # se o autor for excluído, exclui também os livros
        related_name='livros'                   # permite acessar livros via autor.livros.all()
    )
    isbn = models.CharField(max_length=13, unique=True)  # ISBN único do livro
    paginas = models.IntegerField()       # número de páginas
    ano_publicacao = models.IntegerField()  # ano de publicação

    def __str__(self):
        return f"{self.titulo} ({self.autor.nome})"  # representação em string do livro