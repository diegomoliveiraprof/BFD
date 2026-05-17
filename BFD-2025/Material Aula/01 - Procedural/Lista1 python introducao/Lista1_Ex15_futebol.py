"""
Lista de exercícios pyhton introdução:
15 - Você foi contratado para desenvolver um sistema simples para gerenciar um campeonato de futebol. O sistema deve usar um dicionário onde as chaves são os nomes dos times 
 e os valores são os pontos conquistados. O programa deve apresentar o seguinte menu:
1. Adicionar time: permite cadastrar um novo time com 0 pontos iniciais.
2. Registrar resultado de partida: o usuário informa os nomes de dois times e o resultado da partida (quantidade de gols de cada time). O programa atualiza os 
pontos dos times: 3 pontos para o vencedor, 1 ponto para empate, 0 para o perdedor.
3. Mostrar classificação: exibe a lista dos times e seus pontos, ordenada do maior para o menor número de pontos.
4. Remover time: permite remover um time da competição.
5. Sair
O programa deve funcionar em loop até o usuário escolher sair. Utilizar função.
"""
def addTime(dicPontos):
    print("\n==Adicionar time==")
    time=input("Time: ").strip().lower().title()

    if time not in dicPontos:
        dicPontos[time] = 0
    else:
        print("Time já cadastrado.")
    
    #print(dicPontos)

def registraPartida(dicPontos):
    print("\n==Retistrar partida==")
    time1=input("Time 1: ").strip().lower().title()
    time2=input("Time 2: ").strip().lower().title()

    if time1 in dicPontos and time2 in dicPontos:
        golsTime1 = int( input("Gosl do time 1: "))
        golsTime2 = int( input("Gosl do time 2: "))

        if golsTime1 > golsTime2:
            dicPontos[time1] += 3
        elif golsTime1 == golsTime2:
            dicPontos[time1] += 1
            dicPontos[time2] += 1
        else:
            dicPontos[time2] +=3
    else:
        print("Time(s) não cadastrado(s).")
    #print(dicPontos)

def mostraClassificacao(dicPontos):
    print("\n==Lista de classificação==")
    dicOrdenado = dict(sorted(dicPontos.items(), key=lambda tm: tm[1], reverse=True))
    for time, pont in dicOrdenado.items():
        print(f"{time} : {pont}")

def removeTime(dicPontos):
    print("\n==Remover time==")
    time=input("Time: ").strip().lower().title()

    if time in dicPontos: 
        dicPontos.pop(time)
        print(f"REMOVIDO -- Time: {time}")
    else:
         print("Time não cadastrado.")   
    #print(dicPontos)

def menu(dicPontos):
    
    while True:
        print("\n== Menu ==\n1. Adicionar time.\n2. Registrar partida\n3. Mostrar classificação\n4. Remover time\n5. Sair")
        op = 0
        op = input("Ecolha a opção: ").strip()

        if op == '5':
            print("Saindo...")
            break
        elif op == '4':
            removeTime(dicPontos)
        elif op == '3':
            mostraClassificacao(dicPontos)
        elif op == '2':
            registraPartida(dicPontos)
        elif op == '1':
            addTime(dicPontos)
        else:
            print ("Escolha inválida")

def main():
    dicPontos={"Flamengo": 11,"Palmeiras": 10, "Corinthians": 0,"São Paulo": 9,"Atlético-MG": 0,"Grêmio": 3,"Internacional": 0,"Botafogo": 0,"Vasco": 0,"Cruzeiro": 20 }

    menu(dicPontos)

if __name__ == "__main__":
    main()