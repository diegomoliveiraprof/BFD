"""
Atividade de Fixação - Slide 2.1
1 - Crie um código que solicite ao usuário que digite um valor inteiro, 
trate o erro caso um valor diferente seja digitado 
"""

class TesteInteiro:

    def recebeInteiro(self):
        try:
            valor = int(input("Digite um valor inteiro: "))
            print("Valor digitado é inteiro!")
        except ValueError:
            print("Valor digitado não é inteiro!")

teste = TesteInteiro()

teste.recebeInteiro()
    