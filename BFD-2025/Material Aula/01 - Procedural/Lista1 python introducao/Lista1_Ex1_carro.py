"""
Lista de exercícios pyhton introdução:

1 - O custo ao consumidor de um carro novo é a soma do custo de fábrica com a porcentagem do distribuidor e 
dos impostos (aplicados ao custo de fábrica). Supondo que a porcentagem do distribuidor seja de 12% do 
preço de fábrica e os impostos de 30% do preço de fábrica, fazer um programa em Python para ler o 
custo de fábrica de um carro e imprimir o custo ao consumidor.
"""
def precFinal(custo_fabrica):
    imposto = custo_fabrica * 0.30
    distribuidor = custo_fabrica * 0.12
    custo_consumidor = custo_fabrica + imposto + distribuidor
    return custo_consumidor


def main():
    custo_fabrica = float(input("Digite o custo de fábrica: "))
    precoConsumidor = precFinal(custo_fabrica)

    print(f"O custo ao consumidor final será: R${precoConsumidor}")


if __name__ == "__main__":
    main()
