"""
Atividade de Fixação - Slide 2.2
2 - Crie um código para dividir dois números informados pelo usuário, tratando erros de entrada e divisão por zero.
"""

class Calcula:

    def divide(self):
        try:
            valor1 = float(input("Digite o primeiro valor: "))
            valor2 = float(input("Digite o segundo valor: "))
            print("Resultado: ", valor1/valor2)
        except ValueError:
            print("Valor inválido!")
        except ZeroDivisionError:
            print("Erro. Divisão por Zero!")


calc=Calcula()

calc.divide()