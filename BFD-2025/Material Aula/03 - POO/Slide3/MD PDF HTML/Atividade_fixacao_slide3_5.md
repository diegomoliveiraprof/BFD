
## Atividade de Fixação - Slide 3.5

## Descrição

Crie código que demonstre uma hierarquia de classes relacionada a animais. O programa deve conter:
Uma classe base chamada Animal, que possui:
Um atributo nome.
Um método chamado `falar()` que imprime uma mensagem genérica indicando que o animal está fazendo um som.
Uma classe derivada chamada Cachorro, que herda de Animal e possui:
Um atributo adicional raca.
O método `__init__()` deve utilizar `super()` para chamar o construtor da classe Animal.
Um método  `falar()`  sobrescreve o da classe base, utilizando `super()`  para reaproveitar a mensagem genérica e adicionar uma mensagem específica de cachorro.
Crie uma instância da classe Cachorro e exiba o resultado.


## Solução
```python

class Animal:
    def __init__(self, nome):
        self.nome = nome

    def falar(self):
        print(f"{self.nome} está emitindo sons!.")

class Cachorro(Animal):
    def __init__(self, nome, raca):
        super().__init__(nome)
        self.raca = raca

    def falar(self):
        super().falar()
        print(f"ele é um {self.raca}.")
        print(f"O som que ele emite é um latido.")

class Passaro(Animal):
    def __init__(self, nome, raca):
        super().__init__(nome)
        self.raca = raca

    def falar(self):
        super().falar()
        print(f"ele é um {self.raca}.")
        print(f"O som que ele emite é um piado.")

```
## Testes
```python

print()
animal1 = Animal("Animal Genérico")
cachorro1 = Cachorro("Rex", "Labrador")
passaro1 = Passaro("Barulhento", "Canário")

animal1.falar()
print()
cachorro1.falar()
print()
passaro1.falar()

