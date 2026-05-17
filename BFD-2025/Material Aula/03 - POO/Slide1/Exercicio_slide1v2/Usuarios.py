
class Usuario():
    def __init__(self, nome, matricula):
        self.nome = nome
        self.__matricula = matricula
        self.__emprestimos = list()

    def getMatricula(self):
        return self.__matricula
    
    def setMatricula(self, novaMatricula):
        self.__matricula = novaMatricula
    
    def listaEmprestimos(self):
        if self.__emprestimos:
            
            print(f"Empréstimos de {self.nome}: ")
            for livro in self.__emprestimos:
                print(f"{livro.getTitulo()} - Autor: {livro.getAutor()} - ID: {livro.getId()}")
        else:
            
            print(f"Sem empréstimos para {self.nome}")
    
    def emprestar(self, livro):
        if not livro in self.__emprestimos:
            self.__emprestimos.append(livro)
        else:
            print(f"Livro já etá emprestado para {self.nome}")
    
    def devolver(self, livro):
        if livro in self.__emprestimos:
            self.__emprestimos.remove(livro)
            print(f"Livro: {livro.getTitulo()} DEVOLVIDO")
        else:
            print(f"Livro não está emprestado para {self.nome}")