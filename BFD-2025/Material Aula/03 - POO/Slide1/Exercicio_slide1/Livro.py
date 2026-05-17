from random import randint
class Livro():

    
   def __init__(self, titulo,autor):
      self.__titulo = titulo
      self.__autor = autor
      self.__id = randint(1,100)
    
   def getID(self):
      return self.__id
    
   def getTitulo(self):
       return self.__titulo

   def getAutor(self):
       return self.__autor
   
   def setTitulo(self, novoTitulo):
       self.__titulo = novoTitulo
    
   def setAutor(self, novoAutor):
       self.__autor = novoAutor


    
