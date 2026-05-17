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
            
            for i, livro in enumerate(self.__emprestimos, start=1):
                print(f"{i} - Titulo: {livro.getTitulo()}, Autor: {livro.getAutor()}, ID: {livro.getID()}")
            return True
        else:
            print("Usuário sem empréstimos")
            return False
        
    def __str__(self):
        return f"Nome: {self.nome} - Matrícula: {self.__matricula}"