"""
Lista de exercícios pyhton introdução:
8 - Faça um programa em Python que leia dois valores inteiros, x e y. Por meio de multiplicações sucessivas, calcule e exiba a função de exponenciação xy 
(Obs: quando o valor de y for 0, não importa o valor de x, o resultado sempre será 1. Utilizar função).
"""
def expo(x, y):
    if y == 0:
        return 1 #qualquer número elevado a 0 = 1
    
    resultado = 1
    for _ in range(y):
        resultado *= x #Exemplo: 2^3 = 2*2*2 = 8 , base vezes ela mesma n/y vezes  
    return resultado

def main():

    x = int(input("Valor x (base): "))
    y = int(input("Valor de y (expoente): "))
    res= expo(x, y)
    print(f"{x} elevado a {y} é igual a {res}")

if __name__ == "__main__":
    main()