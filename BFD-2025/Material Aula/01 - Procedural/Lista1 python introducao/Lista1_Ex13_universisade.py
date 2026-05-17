"""
Lista de exercícios pyhton introdução:
13 - Uma universidade está organizando os dados de participação dos alunos em dois eventos acadêmicos: 
uma palestra sobre Inteligência Artificial e um workshop de Programação em Python. Os dados de presença 
são armazenados em dois conjuntos distintos: palestra_ia e workshop_python, contendo os nomes dos alunos que participaram de cada evento. 
Escreva um programa em Python com o seguinte menu interativo:
 1. Adicionar aluno a um evento: O programa deve perguntar o nome do aluno e em qual evento ele participou (IA ou Python) e adicionar o nome ao conjunto correspondente.
 2. Mostrar alunos que participaram de ambos os eventos: Exiba os nomes que aparecem nos dois conjuntos (interseção).
 3. Mostrar alunos que participaram somente da palestra de IA: Exiba os nomes que estão no conjunto da palestra, mas não no workshop (diferença).
 4. Mostrar alunos que participaram de pelo menos um evento: Exiba a união dos dois conjuntos, sem 	repetições.
 5. Verificar participação de um aluno: Solicite o nome de um aluno e diga se ele participou de ambos, somente 	um ou nenhum dos eventos.
 6. Sair
"""
def ambosEventos(palestra_ia,workshop_python):
    novaLista = list(palestra_ia & workshop_python)
    print(f"\nParticiparam de ambos os eventos:")
    for estudante in novaLista:
        print(estudante)

def apenasPalestra(palestra_ia,workshop_python):
    novaLista = list(palestra_ia - workshop_python)
    print(f"\nParticiparam apenas da palestra de IA:")
    for estudante in novaLista:
        print(estudante)

def minimoUmEvento(palestra_ia,workshop_python):
    novaLista = list(palestra_ia | workshop_python)
    print(f"\nParticiparam de pelo menos um evento:")
    for estudante in novaLista:
        print(estudante)

def consultaAluno(palestra_ia,workshop_python):
    nome = input("Nome estudante: ").strip().lower().title()
    ambos= list(palestra_ia & workshop_python)
    if nome in ambos:
         print(f"Estudante: {nome}, participou de ambos os eventos")
    elif nome in palestra_ia:
        print(f"Estudante: {nome}, participou apenas da Palestra de IA")
    elif nome in workshop_python:
        print(f"Estudante: {nome}, participou apenas do Workshop de Python")
    else:
        print("Nome não encontrado")

def addAluno(palestra_ia,workshop_python):
    nome = input("Nome do estudante: ").strip().lower().title()
    print("Eventos:\n1. Palestra IA\n2. Workshop Python.")
    op = input("Evento: ").strip()

    match op:
        case '1':
            palestra_ia.add(nome)
            print("Palestra IA: ", palestra_ia,"\n")
        case '2':
            workshop_python.add(nome)
            print("Workshop Python: ", workshop_python,"\n")
        case _:
            print("\nOpção inválida!\n")

def menu(palestra_ia,workshop_python):
    
    while True:
        print("\n==Menu==\n1. Adicionar aluno a um evento.\n2. Ambos os eventos\n3. Somente da palestra de IA\n4. Pelo menos um evento\n5. Participação de um aluno \n6. Sair")
        op = 0
        op = input("Ecolha a opção: ").strip()

        if op == '6':
            print("Saindo...")
            break
        elif op == '5':
            consultaAluno(palestra_ia,workshop_python)
        elif op == '4':
            minimoUmEvento(palestra_ia,workshop_python)
        elif op == '3':
            apenasPalestra(palestra_ia,workshop_python)
        elif op == '2':
            ambosEventos(palestra_ia,workshop_python)
        elif op == '1':
            addAluno(palestra_ia,workshop_python)
        else:
            print ("Escolha inválida")

def main():
    palestra_ia = set()
    workshop_python = set()

    palestra_ia = {'Joao','Maria', 'Jose','Ana'}
    workshop_python = {'Joao','Maria','Fabio', 'Marcus'}

    menu(palestra_ia,workshop_python)

if __name__ == "__main__":
    main()