"""Versão sem Menu"""

from Livros import Livro
from Usuarios import Usuario

# Criando livros
livro1 = Livro("1984", "George Orwell")
livro2 = Livro("O Alienista", "Machado de Assis")

# Criando usuário
usuario1 = Usuario("Fulano", 2023001)

#Empréstimos
print("Empestando: ")
usuario1.emprestar(livro1)
usuario1.emprestar(livro2)
usuario1.listaEmprestimos()

# Devolução
print("\nDevolvendo: ")
usuario1.devolver(livro1)
usuario1.listaEmprestimos()
print("\n")