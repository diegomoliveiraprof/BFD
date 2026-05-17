"""
Lista de exercícios pyhton introdução:
11 - Escreva um programa em Python que simule o controle de uma sala de cinema. 
O cinema possui 10 assentos numerados de 1 a 10, e o programa deve manter uma lista de ocupação dos assentos 
(com valores booleanos, onde True indica ocupado e False indica livre). O usuário poderá interagir com o sistema por meio de um menu com as seguintes opções:
 1. Reservar um assento
 2. Liberar um assento
 3. Mostrar mapa de ocupação (exibindo quais assentos estão ocupados e quais estão livres)
 4. Sair
O programa deve impedir a reserva de assentos já ocupados e a liberação de assentos que já estão livres. Utilizar função.
"""
def liberaAcento(lstAcentos):
    disponiveis, ocupados = listarAcentos(lstAcentos)
    if disponiveis >= len(lstAcentos):
        print("TODOS OS ACENTOS ESTÃO LIBERADOS!")
        return
    op = int(input("Liberação de acento.\nEscolha o numero do acento: "))
    if 0 < op <= len(lstAcentos):
      for acento in lstAcentos:
          if acento['numero'] == op:
              if  acento['reserva']:
                  acento['reserva'] = False
                  print("Acento:", acento["numero"]," - Agora LIBERADO")
              else:
                  print("Acento:", acento["numero"]," - já está LIVRE")
    else:
      print("Valor inválido")   

def reservaAcento(lstAcentos):
    disponiveis, ocupados = listarAcentos(lstAcentos)
    if ocupados >= len(lstAcentos):
        print("TODOS OS ACENTOS ESTÃO OCUPADOS!")
        return
    op = int(input("Reva de acento.\nEscolha o numero do acento: "))
    if 0 < op <= len(lstAcentos):

      for acento in lstAcentos:
          if acento['numero'] == op:
             if not acento['reserva']:
                 acento['reserva'] = True
                 print("Acento:", acento["numero"]," - Agora RESERVADO")
             else:
                 print("Acento:", acento["numero"]," - já está RESERVADO")
    else:
      print("Valor inválido")

def listarAcentos(lstAcentos):
    contReserva=0
    contLivre=0
    for acento in lstAcentos:
        if acento["reserva"]:
            print("Acento:", acento["numero"]," -   Reservado")
            contReserva +=1
        else:
            print("Acento:", acento["numero"]," - Livre")
            contLivre +=1
    print(f"\nAcentos Livres: {contLivre} -- Acentos ocupados: {contReserva}\n")
    return contLivre, contReserva


def menu(lstAcentos):

    opc=0

    while True:
        print("==Menu==:\n\t1-Reservar.\n\t2-Liberar.\n\t3-Mapa de ocupação.\n\t4-Sair")
        opc = input("Opção: ").strip()
        if opc == '4':
            print("Saindo...\n")
            break
        elif opc == '3':
            listarAcentos(lstAcentos)
        elif opc == '2':
            liberaAcento(lstAcentos)
        elif opc == '1':
            reservaAcento(lstAcentos)
        else:
            print("Opção inválida!")


def main():

    lstAcentos = [{"numero":i, "reserva":False} for i in range(1,11,)]

    menu(lstAcentos)

if __name__ == "__main__":
    main()