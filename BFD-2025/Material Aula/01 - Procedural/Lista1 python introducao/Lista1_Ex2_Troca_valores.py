"""
Lista de exercícios pyhton introdução:

2 - Faça um programa em Python que leia dois números inteiros 
quaisquer para as variáveis A e B, efetue a troca dos valores 
de forma que A passe a armazenar o valor de B e que B passe 
armazenar o valor de A e que imprima os valores trocados.
Solução 2 para a função de troca é 

def trocaValor(a,b):
    return b, a 

*sem efetuar a troca de fato
"""


def trocaValor(a,b):
    temp= a
    a=b
    b=temp
    return a,b

def main():
    a= int(input("Valor de A: "))
    b= int(input("Valor de B: "))

    novoA, novoB = trocaValor(a,b)

    print(f"Novo valor de A: {novoA} \nNovo valor de B: {novoB}")
    

if __name__ == "__main__":
    main()