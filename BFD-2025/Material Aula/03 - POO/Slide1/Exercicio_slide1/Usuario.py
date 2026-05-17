class Usuario():
    def __init__(self,nome,matricula):
        self.nome = nome
        self.__matricula = matricula
        self.__emprestimos = list()

    def setMatricula(self, novaMatricula):
        self.__matricula = novaMatricula
    
    def getMatricula(self):
        return self.__matricula
    
    def getEmprestimos(self):
        return self.__emprestimos
    
    def emprestar(self, novoLivro):
        self.__emprestimos.append(novoLivro)

    def devolver(self, livroRemover):
        indice = self.__emprestimos.index(livroRemover)
        #print(self.__emprestimos)
        return self.__emprestimos.pop(indice)
    

