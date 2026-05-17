saldo= float(1000)

senha = "1234"
tentativa=0
logado = False

while True:
    if tentativa < 3:
        tentativa+=1
        senhaDigitada = input("Digite sua senha: ")
        if senha == senhaDigitada:
            logado = True
            break
        else:
            print(f"\nSenha incorreta!\nTentativa {tentativa} de 3")

    else:
        print("\nExedido o limite de tentativas!\nSaindo...\n")
        break


while logado:
    print("\n==Bem vindo ao caixa eletrônico==\n")

    print("Opções: ")
    print("\n\t1-Consultar Saldo.\n\t2-Depositar.\n\t3-Sacar dinheiro.\n\t4-Sair\n")
    op = int(input("Escolha uma opção: "))

    if op == 1:
        print("\nConsulta de sadlo\n")
        print("\nSaldo atual: ", saldo)
    
    elif op == 2:
        print("\nDeposito:")
        dp=float(input("\nValor do deposito: "))
        saldo += dp
    
    elif op == 3:
        print("\nSaque:")
        sq=float(input("\nValor do saque: "))
        if sq <= saldo:
            saldo -= sq
        else:
            print("\nSaldo insuficiente")
    
    elif op == 4:
        print("Saindo...")
        break
    else:
        print("\nOpção inválida")