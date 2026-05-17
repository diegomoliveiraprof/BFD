# Atividade de fixação

## Descrição

Criar uma classe Pessoa utilizando, método construtor, atributos de classe, atributos estáticos, atributos de instância, métodos de classe e métodos de instância.

```python
# Definição da classe Pessoa, representando um indivíduo com atributos e métodos.

class Pessoa:
  
  # Atributos de classe: compartilhados por todas as instâncias.
  NACIONALIDADE = 'BR'   # Atributo de classe : Estático / Constante 
  
  contador = 0           # Atributo de classe: Normal.
  
  lingua = "pt_BR"       # Atributo de classe: Normal.

  
  # Método construtor: inicializa os atributos de instância.
  def __init__(self, nome, idade):
    self.nome = nome     # Atributo de instância: nome da pessoa.
    self.idade = idade   # Atributo de instância: idade da pessoa.
    Pessoa.contador +=1  # Incrementa o contador de pessoas criadas.

  # Método de instância: diminui a idade da pessoa.
  def diminueIdade(self, valor=1):
    self.idade = self.idade - valor

  # Método de instância: aumenta a idade da pessoa.
  def aumentaIdade(self, valor=1):
    self.idade += valor

  # Método de classe: modifica o atributo de classe 'lingua'.
  @classmethod
  def modificaLingua(cls):
    Pessoa.lingua = "pt"
```
## Explicação
Neste código foram aplicados os sequintes conceitos:
 - **Classe:** modelo para criar objetos (instâncias).
 - **Atributos de classe:** compartilhados por todas as instâncias.
 - **Atributos de instância:** exclusivos de cada objeto.
 - **Métodos de instância:** operam sobre atributos do objeto.
 - **Método de classe:** opera sobre atributos da classe, não de uma instância específica.
 - **Construtor ( _ __init\__ _ ) :** inicializa atributos da instâcia ao criar o objeto.

## Testando

```python
# Instanciando os objetos
p1 = Pessoa('Fulano', 40)
p2 = Pessoa('Siclano', 30)
p3 = Pessoa('Beltrano', 20)



# Acessando os atributos e métodos
print("p1: nome:", p1.nome)
print("p1: idade:", p1.idade)
print()
print("p2: nome:", p2.nome)
print("p2: idade:", p2.idade)
print()
print("p3: nome:", p3.nome)
print("p3: idade:", p3.idade)
print()
print("Aumentando a idade de p1")
p1.autmentaIdade()
print("p1: idade:", p1.idade)
print()
print("Diminuindo a idade de p2")
p2.diminueIdade()
print("p2: idade:", p2.idade)
print()
print("Verificando o atributo de classe NACIONALIDADE")
print("p1: NACIONALIDADE:",p1.NACIONALIDADE)
print("p2: NACIONALIDADE:",p2.NACIONALIDADE)
print()
print("Verificando o atributo de classe contador")
print("Pessoa.contador:",Pessoa.contador)
print("p1.contador:",p1.contador)
print("p2.contador:",p1.contador)
print()
print("Verificando o atributo de classe lingua")
print("Pessoa.lingua:",Pessoa.lingua)
print("p1.lingua:",p1.lingua)
print()
print("Modificando o atributo de classe lingua")
Pessoa.modificaLingua()
print("Pessoa.lingua:",Pessoa.lingua)
print("p1.lingua:",p1.lingua)
```