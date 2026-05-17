
## Slide 3 - Exercício 1 - Livros

## Descrição

Implemente um sistema orientado a objetos em Python para representar uma biblioteca com as classes Biblioteca, Livro, Autor e Usuario, aplicando os conceitos de associação, agregação, composição e dependência. 
A classe Autor deve armazenar nome e nacionalidade; 
A classe Livro deve conter título, ano e uma referência a um Autor (agregação). 
A Biblioteca deve possuir um nome e ser responsável por criar e armazenar os livros internamente (composição). 
A classe Usuário deve conter o nome e manter uma referência à Biblioteca à qual está associado (associação), além de possuir um método para pegar um livro emprestado, usando temporariamente o livro sem armazená-lo (dependência).


## Solução
```python
# Classe Autor - agregação
# Classe simples, usada para agregação em Livro
class Autor:
    def __init__(self,nome,nacionalidade):
        self.nome = nome
        self.nacionalidade = nacionalidade
   
    def getAutor(self):
        return f"Autor(a): {self.nome} - Nacionalidade: {self.nacionalidade}"

# Classe Livro - agregação com Autor
class Livro:
    def __init__(self, titulo, ano, autor:Autor):
        self.titulo = titulo
        self.ano = ano
        self.autor = autor # Agregação: Livro tem um Autor, mas Autor existe independentemente de Livro

    def getLivro(self):
        return f"Livro: {self.titulo} - Ano: {self.ano} \n{self.autor.getAutor()}"
    
# Classe Biblioteca (Composição com Livro)
class Biblioteca:
    def __init__(self, nome):
        self.bNome = nome
        self.listaLivros = [] # Composição: Biblioteca é responsável por criar e armazenar os livros
    
    # Biblioteca cria e gerencia os objetos Livro (composição)
    def addLivros(self,titulo, ano,autor:Autor):
        livro = Livro(titulo, ano,autor) #Composição - Biblioteca cria e possui o Livro
        self.listaLivros.append(livro)
    

    def exibirColecaoLivros(self):
        print(f"\nLivos da Biblioteca {self.bNome} ")
        i =0
        if self.listaLivros:
            for livro in self.listaLivros:
                i +=1
                print(f"{i} - {livro.getLivro()}\n")
        else:
            print('Coleção de livros vazia!')

    # Método para obter um livro específico pelo ID (índice)
    def getItem(self, id):
        id = id - 1
        if self.listaLivros:
            if id >=0 and id <=len(self.listaLivros):
                return self.listaLivros[id]
            else:
                return False
        else:
            print('Coleção de livros vazia!')

# Classe Usuario (Associação com Biblioteca + Dependência com Livro)
class Usuario:
    def __init__(self, nome, bib=None):
        self.uNome = nome
        self.bib = bib # Associação: Usuario pode ou não estar associado a uma Biblioteca

    def emprestaLivro(self, idLivro):
        # Dependência: Usuario depende temporariamente de Livro para realizar a ação de empréstimo
        livro = bibliotecaNacional.getItem(idLivro)
        if  livro:
            print(f'{self.uNome} Emprestando:\n{livro.getLivro()}\n')
        else:
            print(f'Livro número {idLivro} não encontrado')


```
## Testes
```python

#Criando objetos
autor1 = Autor('Agatha Christie', 'Britânica')
autor2 = Autor('Arthur Conan Doyle', 'Britânico')

bibliotecaNacional = Biblioteca('Biblioteca Nacional')
usuario1 = Usuario('Fulano',bibliotecaNacional) # Associação

# Adicionando livros à biblioteca
bibliotecaNacional.addLivros('O Misterioso caso de Styles',1920,autor1)
bibliotecaNacional.addLivros('O Signo dos Quatro',1890,autor2)
bibliotecaNacional.addLivros('Um estudo em vermelho',1894,autor2)

# Exibindo a coleção de livros
bibliotecaNacional.exibirColecaoLivros()

# Testando o método de empréstimo
# Dependência: Usuario usa Livro temporariamente, sem armazená-lo
usuario1.emprestaLivro(5) # Dependência
usuario1.emprestaLivro(2) # Dependência
usuario1.emprestaLivro(3) # Dependência

````


___Conceitos de associação, agregação, composição e dependência___

***Associação:*** Usuario mantém uma referência à Biblioteca.


***Agregação:*** Livro possui um Autor, mas o autor existe independentemente do livro.


***Composição:*** Biblioteca é responsável por criar e armazenar os livros.


***Dependência:*** O método emprestaLivro do Usuario utiliza temporariamente um livro para realizar o empréstimo.
