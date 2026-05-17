
# Atividade de fixação

## Descrição
Criar uma classe utilizando, método construtor, atributos de classe, atributos estáticos, 
atributos de instância, métodos de classe e métodos de instância.

## Exemplo
```python
class Estudante:

 #método construtor
 def __init__(self, nome, idade):
   pass

 #método de instância - modifica atributos da instância
 def atualizaIdade(self, novaIdade):
   pass


 #métodos de classe - modifica apenas atributos da classe
 @classmethod
 def modificaEscola(cls, novaEscola):
   pass
```
## Solução
```python

class Estudante:
    escola = 'IFB'
    ESTADO_UF = 'DF'
    contadorEstudantes = 0

    #método construtor
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        Estudante.contadorEstudantes += 1

    #método de instância - modifica atributos da instância
    def atualizaIdade(self, novaIdade=1):
        self.idade += novaIdade

    #métodos de classe - modifica apenas atributos da classe
    @classmethod
    def modificaEscola(cls, novaEscola):
        cls.escola = novaEscola
```
## Testes
```python
e1 = Estudante('Fulano', 13)
print(f"Quantidade de estudantes: {Estudante.contadorEstudantes}")
print(f"Nome: {e1.nome}, Idade: {e1.idade}, Escola: {e1.escola}, UF: {e1.ESTADO_UF}")

e1.atualizaIdade()
Estudante.modificaEscola('GDF')

print(f"Quantidade de estudantes: {Estudante.contadorEstudantes}")
print(f"Nome: {e1.nome}, Idade: {e1.idade}, Escola: {e1.escola}, UF: {e1.ESTADO_UF}")

e2=Estudante('Siclano', 10)
print(f"Quantidade de estudantes: {Estudante.contadorEstudantes}")