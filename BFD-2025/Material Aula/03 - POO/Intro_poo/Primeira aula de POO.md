# Aula de POO Python

## Programação Procedural

Representação de um item como um dicionário, um a um.

```python
#veículo
marca = 'GM'
rodas = 4
cor = 'branco'
ano = "2000"

veiculo1 = {'marca': 'GM', 'rodas': 4, 'cor': 'branco', 'ano':2000}
veiculo2 = {'marca': 'Fiat', 'rodas': 4, 'cor': 'preto', 'ano':2000}

print(veiculo1)
print(veiculo2)
```

Criar função para criar o dicionário (retorna a representação do item)

```python
def criaVeiculo(marca, rodas, cor, ano):
    veiculo = {'marca': marca, 'rodas': rodas, 'cor': cor, 'ano': ano}
    return veiculo

veiculo1 = criaVeiculo('GM', 4, 'branco', 2000)
veiculo2 = criaVeiculo('Fiat', 4, 'preto', 2000)

print(veiculo1)
print(veiculo2)
```

Criar função para editar o item

```python
def aumentaAno(veiculo, ano):
    veiculo['ano'] += ano

aumentaAno(veiculo1, 5)
print(veiculo1) 

def diminuiAno(veiculo, ano):
    veiculo['ano'] -= ano

diminuiAno(veiculo2, 10)
print(veiculo2)
```

## POO - Programação Orientada a Objetos

Criando uma classe:

```python
#Criando a classe Veiculo
class Veiculo():
  pass # Classe vazia

#instanciando um objeto do tipo veiculo
v1 = Veiculo()

print(type(v1))

#saída: <class '__main__.Veiculo'>
```

Função construtora `__init__()`

Função que inicializa o objeto.

```python
class Veiculo():
  def __init__(self): #Função executada na criação do objeto, recebe self (o próprio objeto) como argumento
    print("Objeto criado")

v1 = Veiculo()

```

Atributos - Características do objeto

```python
class Veiculo():
  def __init__(self):
    self.marca = 'GM'
    self.rodas = 4
    self.cor = 'branco'
    self.ano = 2000
    self.ligado = False

v1 = Veiculo()
print(v1) #Saida: <__main__.Veiculo object at 0x7da6405a5e90>
```

Criar objeto com o método construtor - substituindo valores fixos por variáveis

```python
class Veiculo():
  def __init__(self,marca,rodas,cor,ano):
    self.marca = marca
    self.rodas = rodas
    self.cor = cor
    self.ano = ano
    self.ligado = False

v1 = Veiculo('Fiat', 4, 'Vermelho', 2000)
print(v1) #Saida: <__main__.Veiculo object at 0x7da6405a5e90>
```

Acessando os atributos individualmente

```python
class Veiculo():
  def __init__(self,marca,rodas,cor,ano):
    self.marca = marca
    self.rodas = rodas
    self.cor = cor
    self.ano = ano
    self.ligado = False

v1 = Veiculo('Fiat', 4, 'Vermelho', 2000)

#acessando cada atributo individualmente
print(v1.marca)
print(v1.rodas)
print(v1.cor)
print(v1.ano)
```

Modificando atributos

```python
class Veiculo():
  def __init__(self,marca,rodas,cor,ano):
    self.marca = marca
    self.rodas = rodas
    self.cor = cor
    self.ano = ano
    self.ligado = False

v1 = Veiculo('Fiat', 4, 'Vermelho', 2000)

#acessando cada atributo individualmente
print(v1.marca)
print(v1.rodas)
print(v1.cor)
print(v1.ano)

#saída: 
#Fiat
#4
#Vermelho
# 2000

#modificando atributos
print("\nModificando atributos")
v1.cor = 'Preto'
print(v1.cor)

v1.ano = 2020
print(v1.ano)

#saída:
#Modificando atributos
#Preto
# 2020
```

**Atributos** - Características dos objetos - Ex.: nome, cor, tipo etc.

**Métodos** - Executam ações sobre os objetos - Ex.: trocar a cor, editar nome e etc.

Criando métodos para transformar atributos do objeto.

```python
class Veiculo():
  def __init__(self,marca,rodas,cor,ano):
    self.marca = marca
    self.rodas = rodas
    self.cor = cor
    self.ano = ano
    self.ligado = False

  def ligar(self):
    self.ligado = True
    print('Ligado')
  
  def aumentaAno(self, sobeAno): 
    self.ano += sobeAno

  def diminuiAno(self, desceAno):
    self.ano -= desceAno

v1 = Veiculo('Fiat', 4, 'Vermelho', 2000)

print(v1.ligado)
v1.ligar()
print(v1.ligado)

print(v1.ano)
v1.aumentaAno(5)
print(v1.ano)

v1.diminuiAno(10)
print(v1.ano)

#saída:
#False
#Ligado
#True
# 2000
# 2005
# 1995
```
## Atividade de Fixação

Dada a seguinte classe:
```python
class Veiculo():
  def __init__(self,marca,rodas,cor,ano):
    self.marca = marca
    self.rodas = rodas
    self.cor = cor
    self.ano = ano
    self.ligado = False

  def ligar(self):
    self.ligado = True
    print('Ligado')
  
  def aumentaAno(self, sobeAno): 
    self.ano += sobeAno

  def diminuiAno(self, desceAno):
    self.ano -= desceAno
```
Criar método para desligar o veiculo.

Criar novos atributos.

Criar métodos que modifiquem esses atributos.

Instanciar objetos e testar os atributos e métodos.