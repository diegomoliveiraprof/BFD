""""
Slide 3 - Exercício 1 - Livros
Implemente um sistema orientado a objetos em Python para representar uma biblioteca com as classes Biblioteca, Livro, Autor e Usuario, aplicando os conceitos de associação, agregação, composição e dependência. 
A classe Autor deve armazenar nome e nacionalidade; 
A classe Livro deve conter título, ano e uma referência a um Autor (agregação). 
A Biblioteca deve possuir um nome e ser responsável por criar e armazenar os livros internamente (composição). 
A classe Usuário deve conter o nome e manter uma referência à Biblioteca à qual está associado (associação), além de possuir um método para pegar um livro emprestado, usando temporariamente o livro sem armazená-lo (dependência).
"""

#  Classe Autor – Agregação
class Autor:
    def __init__(self, nome, nacionalidade):
        self.nome = nome
        self.nacionalidade = nacionalidade


#  Classe Livro – Agregação com Autor
class Livro:
    def __init__(self, titulo, ano, autor):
        self.titulo = titulo
        self.ano = ano
        self.autor = autor


#  Classe Biblioteca – Composição com Livro
class Biblioteca:
    def __init__(self, nome):
        self.nome = nome
        self.livros = []

    def adicionar_livro(self, titulo, ano, autor):
        livro = Livro(titulo, ano, autor) #composição - Biblioteca cria e possui o Livro
        self.livros.append(livro)

    def listar_livros(self):
        print(f"Livros na biblioteca '{self.nome}':")   
        for livro in self.livros:
            print(f"- {livro.titulo} ({livro.ano}) por {livro.autor.nome}") 
        

    def buscar_livro_por_titulo(self, titulo):
        for livro in self.livros:
            if livro.titulo == titulo:
                return livro
        return None


#  Classe Usuario – Associação com Biblioteca + Dependência de Livro
class Usuario:
    def __init__(self, nome, biblioteca: Biblioteca):
        self.nome = nome
        self.biblioteca = biblioteca

    def pegar_emprestado(self, titulo):
        livro = self.biblioteca.buscar_livro_por_titulo(titulo)
        if livro:
            print(f"{self.nome} pegou emprestado: {livro.titulo} ({livro.ano}) por {livro.autor.nome}")
        else:
            print(f"{self.nome} não encontrou o livro '{titulo}' na biblioteca '{self.biblioteca.nome}'.")


#  Exemplo de uso
if __name__ == "__main__":
    autor1 = Autor("Machado de Assis", "Brasileiro")
    autor2 = Autor("George Orwell", "Britânico")

    biblioteca = Biblioteca("Biblioteca Central")
    biblioteca.adicionar_livro("Dom Casmurro", 1899, autor1)
    biblioteca.adicionar_livro("1984", 1949, autor2)
    
    print()
    # Listando livros  
    biblioteca.listar_livros()
    print()

    # Criando usuário e pegando livro emprestado
    usuario1 = Usuario("Fulano", biblioteca)
    usuario1.pegar_emprestado("1984")
    usuario1.pegar_emprestado("O Alienista")  # Livro não existente
    print()

    usuario2 = Usuario("Ciclano", biblioteca)
    usuario2.pegar_emprestado("Dom Casmurro")
    print()

