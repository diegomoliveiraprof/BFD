"""
Lista de exercícios pyhton introdução:

5 - Faça um programa em Python que leia a temperatura em graus Celsius e 
determine a classificação da temperatura:

    • Menor que 0°C: Frio extremo
    • De 0°C a 10°C: Frio
    • De 11°C a 25°C: Ameno
    • De 26°C a 35°C: Quente
    • Maior que 35°C: Muito quente
"""
def classificaTemp(tmp):
    if tmp < 0:
        print (f"Temperatura: Frio Extremo")
    elif -1 < tmp < 11:
        print (f"Temperatura: Frio")
    elif 10 < tmp < 26:
        print (f"Temperatura: Ameno")
    elif 25 < tmp < 36:
        print (f"Temperatura: Quente")
    else:
        print (f"Temperatura: Muito Quente")


def main():
    
    classificaTemp(float(input("Digite a temperadura em °C: ")))

if __name__ == "__main__":
    main()