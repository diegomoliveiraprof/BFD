"""
Atividade de Fixação - Slide 2.3
3 - Criar um código que sorteia um número entre 1 e N, 
onde N é fornecido pelo usuário. Tratar erros como entrada não numérica, número negativo ou zero. 
"""
from random import randint

class Sorteio():

    def realizaSorteio(self):
        try:
            fim = int(input("Digite o limite para o sorteio (0 -x): "))
            if fim < 1:
                raise ValueError("Valor inválido!")
            print(f"Valor sorteado entre 0 e {fim}: {randint(0,fim)}")
        except ValueError as e:
            print("Erro:", e)


st=Sorteio()

st.realizaSorteio()
print(".....")