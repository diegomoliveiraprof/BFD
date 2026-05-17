class Veiculo():

    def __init__(self, marca, modelo, quilometragem):
        self.__marca = marca
        self.__modelo = modelo
        self.__quilometragem = quilometragem

    def getMarca(self):
        return self.__marca
    
    def getModelo(self):
        return self.__modelo
    
    def getQuilimetro(self):
        return self.__quilometragem
    
    def setMarca(self, marca):
        self.__marca = marca
    
    def setModelo(self, modelo):
        self.__modelo = modelo
    
    def setQuilimetro(self, quilometro):
        self.__quilometragem = quilometro

def main():
    v1=Veiculo('Fiat',"asdf",123)
    print(v1.getModelo())


if __name__ == "__main__":
    main()
       
    