
## Atividade de Fixação - Slide 3.6

## Descrição

Crie código que demonstre uma hierarquia de classes relacionada a veículos. O programa deve conter:
Uma classe base Veiculo, que possui:
Um atributo marca.
Um método chamado ```descricao()``` que imprime uma mensagem genérica indicando a marca do veículo.
Uma classe derivada chamada Carro, que herda de Veiculo e possui:
Um atributo adicional modelo.
O método `__init__()` deve utilizar `super()` para chamar o construtor da classe Veiculo.
Um método  `descricao()`  sobrescreve o da classe base, utilizando `super()`  para reaproveitar a mensagem genérica e adicionar uma mensagem específica com o atributo modelo.
Crie uma instância da classe e exiba o resultado.


## Solução
```python
class Veiculo:
    def __init__(self, marca):
        self.marca = marca

    def descricao(self):
        print(f"Este veículo é da marca {self.marca}.")

class Carro(Veiculo):
    def __init__(self, marca, modelo):
        super().__init__(marca)
        self.modelo = modelo

    def descricao(self):
        super().descricao()
        print(f"O modelo do carro é {self.modelo}.")

```
## Testes
```python
Veiculo1 = Veiculo("Toyota")
carro1 = Carro("Honda", "Fit")

print()
Veiculo1.descricao()
print()
carro1.descricao() 

