
## Atividade de Fixação - Slide 3.4

## Descrição

Crie um código para demonstrar dependência de Coordenador e Disciplina.
Coordenador tem nome e um Curso.
Disciplina tem nome e uma ementa.
Coordenador deve ser capaz de exibir a ementa, mas sem manter disciplina como atributo.
Crie os objetos, teste os métodos e exiba as informações.


## Solução
```python
class Disciplina:
    def __init__(self, nome, ementa):
        self.nome = nome
        self.ementa = ementa

class Coordenador:
    def __init__(self, nome, curso):
        self.nome = nome
        self.curso = curso

    def exibir_ementa(self, disciplina): # Recebe um objeto Disciplina como parâmetro - dependência
        print(f"Ementa da disciplina {disciplina.nome}: {disciplina.ementa}")

```
## Testes
```python

# Criando objetos
disciplina1 = Disciplina("Matemática", "Estudo dos números, formas e estruturas.")
coordenador1 = Coordenador("Ana Silva", "Engenharia")  


# Testando o método
coordenador1.exibir_ementa(disciplina1)


# Exibindo informações do coordenador
print(f"Coordenador: {coordenador1.nome}, Curso: {coordenador1.curso}")


# Exibindo informações da disciplina
print(f"Disciplina: {disciplina1.nome}, Ementa: {disciplina1.ementa}")

