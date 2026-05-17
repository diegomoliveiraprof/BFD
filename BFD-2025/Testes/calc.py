def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Erro: divisão por zero"
    return a / b

def main():
    print("🧮 Calculadora Simples em Python")
    print("Escolha uma operação:")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")

    escolha = input("Digite sua escolha (1/2/3/4): ")
    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))

    if escolha == "1":
        resultado = somar(a, b)
    elif escolha == "2":
        resultado = subtrair(a, b)
    elif escolha == "3":
        resultado = multiplicar(a, b)
    elif escolha == "4":
        resultado = dividir(a, b)
    else:
        resultado = "Operação inválida."

    print(f"✅ Resultado: {resultado}")

if __name__ == "__main__":
    main()