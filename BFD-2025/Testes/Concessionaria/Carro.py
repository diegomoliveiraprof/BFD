import Veiculo

"""
 import Veiculo
 class Carro(Veiculo.Veiculo):
 
 from Veiculo import Veiculo
 class Carro(Veiculo)
"""     
    
class Carro(Veiculo.Veiculo):
    
    def __init__(self, marca, modelo, quilometragem, portas):
        super().__init__(marca, modelo, quilometragem )
        self.__portas = portas
    
    def getPortas(self):
        return self.__portas
    
    def setPortas(self, portas):
        self.__portas = portas



def main():
    carro1= Carro('GM', "F2000", 200, 4)

    print(carro1.getMarca())

if __name__ == "__main__":
    main()
