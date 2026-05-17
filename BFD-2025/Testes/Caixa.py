saldo = float(1000)
senha_correta=str("1234")
logado = False
tentativas = 0
senha_digitada=""

while True:
    senha_digitada = input("Digite a senha: ")
    tentativas +=1
    if senha_correta == senha_digitada:
        logado = True
        break
    elif tentativas == 3:
        print("Exedeu tentativas!")
        break
    else:
        print("Senha incorreta!")


while logado:

    print("==caixa===")
    print("Opções:")
    print("\t1 - Consulta saldo:\n\t2 - Deposito:\n\t3 - Saque:\n\t4 - Sair:")
    op = int( input("Digite uma opção: "))

    if op == 1:
        print("\nConsulta Saldo:")
        print(f"Saldo: {saldo}")
    elif op == 2:
        print("\nDeposito:")
        dep=float(input("Valor do depósito: "))
        saldo += dep
    elif op == 3:
        print("\nSaque:")
        saq=float(input("Valor do saque: "))
        if saq <= saldo:
            saldo -= saq
        else:
            print("\nSaldo insuficiente")
    elif op == 4:
        print("Saindo!!")
        break
    else:
        print("Opção inválida!")
