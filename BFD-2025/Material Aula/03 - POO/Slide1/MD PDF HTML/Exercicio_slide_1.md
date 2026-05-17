# Execício Slide 1

# Comando
Exercício Slide1.

Crie um sistema para gerenciar contas de uma biblioteca. 

Implemente uma classe Livro, com atributos como título, autor e um identificador único (ID), sendo que todos devem ser privados. 

A classe deve conter um construtor para inicializar os dados e métodos públicos para acessar (get) e modificar (set) os atributos, respeitando o encapsulamento. 
Em seguida, crie uma classe Usuario, com atributos como nome, número de matrícula (privado) e uma lista de livros emprestados. 

Adicione métodos públicos para realizar empréstimos e devoluções de livros, garantindo que a matrícula seja acessada e modificada apenas por métodos. 

Criar menu interativo
1. Listar usuários
2. Listar livros
3. Emprestar livro
4. Devolver livro
5. Listar livros emprestados
6. Sair

## Exemplos

### Classes

Classe Livros

Arquivo: `Livros.py`

```python
from random import randint
class Livros:

    def __init__(self, autor, titulo):
        self.__autor = autor
        self.__titulo = titulo
        self.__id = randint(1,100)
    
    def getAutor(self):
        return self.__autor
    
    def setAutor(self, novoAutor):
        self.__autor = novoAutor
    
    def getTitulo(self):
        return self.__titulo
    
    def setTitulo(self, novoTitulo):
        self.__titulo = novoTitulo
    
    def getID(self):
        return self.__id
```

Classe Usuarios

Arquivo: `Usuarios.py`

```python
class Usuarios:

    def __init__(self,nome, matricula):
        self.nome = nome
        self.__matricula = matricula
        self.__emprestimos = list()
    
    def getMatricula(self):
        return self.__matricula
    
    def setMatricula(self, novoValor):
        self.__matricula = novoValor

    def emprestaLivros(self, livro):
        if not livro in self.__emprestimos:
            self.__emprestimos.append(livro)
            return True
        else:
            return False

    def devolveLivros(self, livro):
        if livro in self.__emprestimos:
            self.__emprestimos.remove(livro)
            return True
        else:
            return False

    def listaEmprestimos(self):
        if self.__emprestimos:
            for livro in self.__emprestimos:
                print(f"Titulo: {livro.getTitulo()}, Autor: {livro.getAutor()}, ID: {livro.getID()}")
        else:
            print("Usuário sem empréstimos")
```
## Testando

Arquivo: `app.py`

```python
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
```

Criar um novo arquivo `app2.py` e implementar o menu interativo, com no mínimo as opções pedidas no comando da questão.