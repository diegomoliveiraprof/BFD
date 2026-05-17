
## Slide 3 - Exercício 2 - Funcionários

## Descrição


Crie um programa em Python utilizando herança para representar um sistema simples de funcionários. 
Implemente uma classe base chamada Funcionario, com os atributos nome (String) e salarioBase (double),
além de um método `calcularSalario()` que retorna o salário base e um método `exibirDados()` que imprime o nome e o salário. 
Em seguida, crie uma subclasse chamada FuncionarioComissionado, que herda de Funcionario e possui o atributo adicional comissao (double). Essa subclasse deve sobrescrever o método `calcularSalario()` para retornar a soma do salário base com a comissão, e também sobrescrever `exibirDados()` para incluir a comissão nas informações exibidas. Por fim, instancie um objeto de cada classe e utilize os métodos definidos para mostrar os dados dos funcionários.

## Solução
```python
class Funcionario:      
    def __init__(self, nome, salarioBase):
        self.nome = nome
        self.salarioBase = salarioBase

    def calcularSalario(self):
        return self.salarioBase

    def exibirDados(self):
        print(f"Nome: {self.nome} - Salário Base: R$ {self.salarioBase:.2f}")

# Subclasse FuncionarioComissionado que herda de Funcionario
class FuncionarioComissionado(Funcionario):
    def __init__(self, nome, salarioBase, comissao):
        super().__init__(nome, salarioBase)  # Chama o construtor da classe base
        self.comissao = comissao

    def calcularSalario(self):
        return self.salarioBase + self.comissao  # Sobrescreve para incluir comissão

    def exibirDados(self):
        super().exibirDados()
        print(f"Comissão: R$ {self.comissao:.2f} - Salário Final: R$ {self.calcularSalario():.2f}")

```
## Testes
```python

# Instanciando objetos e exibindo dados
print()
funcionario1 = Funcionario("Fulano", 3000.00)    
funcionario1.exibirDados()

print()
funcionario2 = FuncionarioComissionado("Ciclano", 2500.00, 500.00)
funcionario2.exibirDados()
print()

````