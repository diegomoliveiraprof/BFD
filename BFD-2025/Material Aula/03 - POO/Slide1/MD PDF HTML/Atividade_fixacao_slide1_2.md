
# Atividade de fixação 2

## Descrição
Criar uma classe utilizando, método construtor, atributos de classe, atributos estáticos, atributos de instância, métodos de classe e métodos de instância. 

Os atributos devem ser privados e acessados somente via métodos públicos getters e setters.


## Exemplo
```python
class Pessoa:
# Atributos de classe privados
  def __init__(self, idade):
    pass # Atributos de instância privados
 
# Métodos de instância públicos
  def diminuiIdade(self, valor=1):
    pass
 
  def aumentaIdade(self, valor=1):
    pass
 
  def getIdade(self):
    pass
 
  def setIdade(self, novaIdade):
    pass

# Métodos de classe públicos
  @classmethod
  def modificaXXXXX(cls, novoValor='xx'):
    pass
```
## Solução
```python

class Pessoa:
# Atributos de classe privados
  __NACIONALIDADE = 'BR' 
  __estadoUF = 'DF'
  __contador = 0 

  def __init__(self, nome, idade):
    # Atributos de instância privados
      self.__nome = nome 
      self.__idade = idade 
      Pessoa.__contador +=1

# Métodos de instância públicos
  def diminuiIdade(self, valor=1):
    self.__idade -= valor
 
  def aumentaIdade(self, valor=1):
    self.__idade += valor
 
  def getIdade(self):
    return self.__idade
  
  def getNome(self):
    return self.__nome
  
  def setNome(self, novoNome):
    self.__nome = novoNome

# Métodos de classe públicos
  @classmethod
  def getUF(cls):
    return cls.__estadoUF  
  
  @classmethod
  def setUF(cls, novoValor):
    cls.__estadoUF = novoValor
    
  @classmethod
  def getContador(cls):
    return cls.__contador
  
  @classmethod
  def getNacionalidade(cls):
    return cls.__NACIONALIDADE
```
## Testes
```python
# Criando primeiro objeto
p1 = Pessoa('Fulano',23)

# Testando os métodos "get" que retornam os valores dos atributos
print(f"Nome: {p1.getNome()}, Idade: {p1.getIdade()}, Nacionalidade: {p1.getNacionalidade()}, UF: {p1.getUF()}")
print(f"Quantidade de pessoas criadas: {Pessoa.getContador()}")

# Testando os métodos "set" que modificam os atributos
p1.aumentaIdade(10)
p1.diminuiIdade()
p1.setNome('Fulano da Silva')
p1.setUF('MG')

# Verificando valores depois das alterações
print("\nVerificando valores depois das alterações:")
print(f"Nome: {p1.getNome()}, Idade: {p1.getIdade()}, Nacionalidade: {p1.getNacionalidade()}, UF: {p1.getUF()}")
print(f"Quantidade de pessoas criadas: {Pessoa.getContador()}")

