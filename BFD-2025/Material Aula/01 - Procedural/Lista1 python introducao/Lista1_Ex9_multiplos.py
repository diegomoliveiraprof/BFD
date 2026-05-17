"""
Lista de exercícios pyhton introdução:
9 - Faça um programa em Python que imprima todos múltiplos de x, entre 1 e 100, onde x é um número informado pelo usuário. Utilizar função.
"""

def multiplos(x):
    print(f"Múltiplos de {x} entre 1 e 100:")
    for i in range(1, 101):
        if i % x == 0:
            print(i)


def main():
    x = int(input("Número inteiro: "))
    multiplos(x)

if __name__ == "__main__":
    main()