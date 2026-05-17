class Veiculo:
  def __init__(self, marca, rodas, cor, ano):
    self.marca = marca
    self.rodas = rodas
    self.cor = cor
    self.ano = ano
    self.ligado = False
  
  #Método de instancia que liga o Veiculo
  def ligar(self):
    self.ligado = True
    print('Ligado')
  
  def aumentaAno(self, sobeAno):
    self.ano += sobeAno

  def dimuneAno(self, desceAno):
    self.ano -= desceAno

v1 = Veiculo("Fiat",4,'Azul', 2000)
print(v1.marca)
print(v1.rodas)
print(v1.cor)
print(v1.ano)


v1.aumentaAno(10)

print(v1.ano)

v1.dimuneAno(2)

print(v1.ano)
