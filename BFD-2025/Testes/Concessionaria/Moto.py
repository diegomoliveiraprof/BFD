from Veiculo import Veiculo

class Moto(Veiculo):

    def __init__(self, marca, modelo, quilometragem, cilindros):
        super().__init__(marca, modelo, quilometragem)

        self.__cilindros = cilindros
    
    def getCilindros(self):
        return self.__cilindros
    
    def setCilindros(self, cilindros):
        self.__cilindros = cilindros


