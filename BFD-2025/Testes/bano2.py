saldo = 1000.00  # saldo inicial

def exibir_menu():
    print("\nMenu:")
    print("1. Depositar")
    print("2. Sacar")
    print("3. Consultar Saldo")
    print("4. Sair")

def depositar(valor):
    global saldo
    saldo += valor
    print(f"✅ Depósito de R$ {valor:.2f} realizado com sucesso. Saldo atual: R$ {saldo:.2f}")

def sacar(valor):
    global saldo
    if valor <= saldo:
        saldo -= valor
        print(f"💸 Saque de R$ {valor:.2f} realizado com sucesso. Saldo atual: R$ {saldo:.2f}")
    else:
        print("⚠️ Saldo insuficiente para realizar o saque.")

def consultar_saldo():
    print(f"📊 Saldo atual: R$ {saldo:.2f}")

def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção (1-4): ")

        if opcao == "1":
            try:
                valor = float(input("Digite o valor a depositar: R$ "))
                depositar(valor)
            except ValueError:
                print("❌ Valor inválido. Digite um número.")

        elif opcao == "2":
            try:
                valor = float(input("Digite o valor a sacar: R$ "))
                sacar(valor)
            except ValueError:
                print("❌ Valor inválido. Digite um número.")

        elif opcao == "3":
            consultar_saldo()

        elif opcao == "4":
            print("👋 Obrigado por usar o Banco Python. Até mais!")
            break

        else:
            print("❌ Opção inválida. Escolha um número de 1 a 4.")

# Executa o programa
main()