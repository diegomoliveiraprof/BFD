"""
Exercício Slide1.
Crie um sistema para gerenciar contas de uma biblioteca. 
Implemente uma classe Livro, com atributos como título, autor e um identificador único (ID), sendo que todos devem ser privados. 
A classe deve conter um construtor para inicializar os dados e métodos públicos para acessar (get) e modificar (set) os atributos, respeitando o encapsulamento. 
Em seguida, crie uma classe Usuario, com atributos como nome, número de matrícula (privado) e uma lista de livros emprestados. 
Adicione métodos públicos para realizar empréstimos e devoluções de livros, garantindo que a matrícula seja acessada e modificada apenas por métodos. 
"""
from Usuarios import Usuarios
from Livros import Livros

# Criando os livros

livro1 = Livros("Maurício de Souza", "Almanaque da Mônica")
livro2 = Livros("Jô Soares","As Esganadas")
livro3 = Livros("Aurélio", "Dicionário")

# Criando Usuários
usuario1 = Usuarios("Fulano", 123)
usuario2 = Usuarios("Siclano", 456)

# Realizar empréstimos
usuario1.emprestaLivros(livro1)
usuario1.emprestaLivros(livro2)

usuario2.emprestaLivros(livro3)

# Listar os empréstimos
print(f"Lista {usuario1.nome} - Matricula: {usuario1.getMatricula()}")
usuario1.listaEmprestimos()

print(f"\nLista {usuario2.nome} - Matricula: {usuario2.getMatricula()}")
usuario2.listaEmprestimos()

# Devolver livro
usuario1.devolveLivros(livro1)
usuario2.devolveLivros(livro3)

print()
# Listar os empréstimos
print(f"Lista {usuario1.nome} - Matricula: {usuario1.getMatricula()}")
usuario1.listaEmprestimos()

print(f"\nLista {usuario2.nome} - Matricula: {usuario2.getMatricula()}")
usuario2.listaEmprestimos()