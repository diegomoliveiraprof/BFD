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
    
    def __str__(self):
        return f"Autor: {self.__autor} - Titulo: {self.__titulo} - ID: {self.__id}"