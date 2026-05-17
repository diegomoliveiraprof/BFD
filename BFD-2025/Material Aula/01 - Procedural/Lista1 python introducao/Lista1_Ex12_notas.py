"""
Lista de exercícios pyhton introdução:
12- Uma escola aplicou provas em várias turmas e deseja registrar as maiores notas obtidas por seus alunos. Cada nota é representada por uma tupla no
 formato: (nome_do_aluno, nota, disciplina). Escreva um programa com o seguinte menu interativo:
 1. Adicionar nota: o usuário deve informar o nome do aluno, a nota (float) e a disciplina, e esses dados devem ser adicionados como uma nova tupla à lista.
 2. Mostrar melhor aluno por disciplina: para cada disciplina presente na lista, exiba o nome do aluno com a maior nota.
 3. Consultar notas por aluno: o usuário digita o nome de um aluno e o programa mostra todas as notas dele, com a respectiva disciplina.
 4. Exibir notas ordenadas (decrescente): mostre todas 	as tuplas da lista ordenadas da maior para a menor 	nota, no formato (nota, nome_do_aluno, disciplina).
 5. Sair
 O programa deve funcionar em laço até que o usuário escolha a opção de sair. Use tuplas para armazenar as notas e manipule-as sem alterar sua estrutura original. Utilizar função.
"""
def listaOrdenada(lstNotas):
    print("\nLista de notas ordenadas:")
    novaLista=[]           #transfomando lista de tuplas em lista de listas para editar a posição da nota de (nome_do_aluno, nota, disciplina) para (nota, nome_do_aluno, disciplina)
    for itemTupla in lstNotas:
        itemLista=list(itemTupla)              #transforma tuplas em listas
        itemLista.insert(0,itemLista.pop(1))   #reorganiza a nota para posição 0
        novaLista.append(tuple(itemLista))     #transforma listas em tuplas
    
    novaListaOrdenada = sorted(novaLista, key=lambda i: i[0]) #ordena de acordo com a menor nota

    for item in novaListaOrdenada:
        print(item)
    print("\n")

def notasPorAluno(lstNotas):
    print("\nNotas por aluno")
    nome = input("Nome aluno:").lower().title().strip()

    resultados = {}
    for aluno, nota, disciplina in lstNotas:
        if aluno == nome:
            resultados[disciplina]=nota

    if resultados:
        print (f"\nAluno: {nome}")
        for chave, valor in resultados.items():
            print(f"{chave}: {valor}")
    else:
       print("\nNome não encontrado!")  
    print("\n")

def alunoPorDisciplina(lstNotas):
    print("\nMelhores resultados por disciplina:")
    melhoresNotas={}    #melhores notas por disciplina
    melhoresAlunos={}   #melhores alunos por disciplina

    for aluno, nota, disciplina in lstNotas:
        if disciplina not in melhoresNotas:
            melhoresNotas[disciplina] = nota
            melhoresAlunos[disciplina] = [aluno]    #lista de alunos, pois podem haver mais de um com melhor nota
        
        elif nota > melhoresNotas[disciplina]:
            melhoresNotas[disciplina] = nota
            melhoresAlunos[disciplina] = [aluno]
        
        elif nota == melhoresNotas[disciplina]:
            melhoresAlunos[disciplina].append(aluno)
    
    for disciplina, alunos in melhoresAlunos.items():

        nota = melhoresNotas[disciplina]
        print(f"{disciplina} : Maior nota: {nota}")
        for nome in alunos:
            print(f"Aluno: {nome} ")
    print("\n")
        
def addNota(lsNotas):
    nota=(
        input("Nome aluno: ").lower().title(),
        float(input("Nota: ")),
        input("Disciplina: ").lower().title()
    )
    lsNotas.append(nota)

def menu(lstNotas):
    
    while True:
        print("==Menu==\n1. Adicionar notas.\n2. Melhor aluno por disciplina\n3. Consultar aluno\n4. Notas ordenadas\n5. Sair")
        op = 0
        op = input("Ecolha a opção: ").strip()

        if op == '5':
            print("Saindo...")
            break
        elif op == '4':
            listaOrdenada(lstNotas)
        elif op == '3':
            notasPorAluno(lstNotas)
        elif op == '2':
            alunoPorDisciplina(lstNotas)
        elif op == '1':
            addNota(lstNotas)
        else:
            print ("Escolha inválida")

def main():
    lstNotas=[]
    lstNotas = [
        ("Fulano", 0, "Matematica"), ("Fulano", 0, "Portugues"), ("Fulano", 10, "Geografia"),
        ("Siclano", 0, "Matematica"), ("Siclano", 10, "Portugues"), ("Siclano", 0, "Geografia"),
        ("Beltrano", 10, "Matematica"), ("Beltrano", 0, "Portugues"), ("Beltrano", 10, "Geografia")
    ]
    menu(lstNotas)

if __name__ == "__main__":
    main()