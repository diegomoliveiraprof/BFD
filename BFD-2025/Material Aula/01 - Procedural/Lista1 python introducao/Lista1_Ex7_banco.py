"""
Lista de exercícios pyhton introdução:
7 - Faça um programa em Python que simula as operações de um banco. O programa deve apresentar um menu com as seguintes opções:
1. Depositar (O programa deve pedir o valor a ser depositado e somá-lo ao saldo)
2. Sacar (O programa deve pedir o valor a ser sacado e subtrair do saldo, desde que o valor seja menor ou igual ao saldo disponível)
3. Consultar Saldo (O programa deve exibir o saldo atual)
4. Sair (O programa termina)
O programa deve manter um saldo inicial de R$ 1000,00 e permitir ao usuário realizar depósitos e saques até que ele escolha a opção "Sair".
"""
def depositar(sld):
    print("\n==Depósito==")

    valor = float(input("Valor Depósito: "))
    print("Valor inválido!!")

    if valor >= 0:
        sld += valor
    else:
        print("Valor inválido")
    return sld

def sacar(sld):
    print("\n==Saque==")

    valor = float(input("Valor Saque: "))
    if valor > 0:
        if valor <= sld:
            sld -=valor
        else:
           print("Saldo insuficiente")
    else:
        print("Valor inválido")
    return sld

def consulta(sld):
    print("\n==Saldo==")
    print (f"Saldo atual: {sld:.2f}")

def menu(saldo):
    opc=0
    while True:

        print("==Menu==:\n\t1-Depositar.\n\t2-Sacar.\n\t3-Consultar Saldo.\n\t4-Sair")
        opc = input("Opção: ").strip()

        if opc == '4':
            print("Saindo...\n")
            break
        elif opc == '3':
            consulta(saldo)
        elif opc == '2':
            saldo = sacar(saldo)                
        elif opc == '1':
            saldo = depositar(saldo)
        else:
            print("Opção inválida!")
        

def main():
    saldo=float(0)

    menu(saldo)

if __name__ == "__main__":
    main()