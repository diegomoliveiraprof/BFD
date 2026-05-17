class Calculadora:
    def somar(self, a, b):
        return a + b

    def subtrair(self, a, b):
        return a - b

    def multiplicar(self, a, b):
        return a * b

    def dividir(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Não é possível dividir por zero.")
        return a / b


def obter_numero(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")


def menu():
    print("\n=== CALCULADORA ===")
    print("1. Soma")
    print("2. Subtração")
    print("3. Multiplicação")
    print("4. Divisão")
    print("5. Sair")


def main():
    calc = Calculadora()
    while True:
        menu()
        escolha = input("Escolha uma opção (1-5): ")

        if escolha == '5':
            print("Encerrando a calculadora. Até mais!")
            break

        if escolha in ['1', '2', '3', '4']:
            num1 = obter_numero("Digite o primeiro número: ")
            num2 = obter_numero("Digite o segundo número: ")

            try:
                if escolha == '1':
                    resultado = calc.somar(num1, num2)
                    operacao = "Soma"
                elif escolha == '2':
                    resultado = calc.subtrair(num1, num2)
                    operacao = "Subtração"
                elif escolha == '3':
                    resultado = calc.multiplicar(num1, num2)
                    operacao = "Multiplicação"
                elif escolha == '4':
                    resultado = calc.dividir(num1, num2)
                    operacao = "Divisão"

                print(f"{operacao} de {num1} e {num2} = {resultado}")

            except ZeroDivisionError as e:
                print(f"Erro: {e}")
        else:
            print("Opção inválida. Escolha um número entre 1 e 5.")


if __name__ == "__main__":
    main()