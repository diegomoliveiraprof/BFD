"""
Lista de exercícios pyhton introdução:
10 - Você foi contratado para desenvolver um pequeno sistema de gerenciamento de uma lista de tarefas pessoais. 
Escreva um programa em Python que utilize um menu interativo para permitir ao usuário as seguintes opções:
 1. Adicionar uma nova tarefa
 2. Listar todas as tarefas
 3. Remover uma tarefa pelo nome
 4. Sair do programa
O programa deve manter as tarefas em uma lista e permitir que o usuário realize várias operações até optar por sair. Utilizar função.
"""
def criaTarefa():
    tarefa={
        "nome":input("Nome tarefa: "),
        "desc":input("Descrição da tarefa: "),
        "data":input("Data: ")
    }
    return tarefa

def verTarefas(lst):
    if len(lst) < 1:
        print("Não existem tarefas cadastradas!")
        return False
    else:
        print("==Tarefas cadastradas:== ")
        for num, tarefa in enumerate(lst, start=1):
            print(f"{num} - Nome: {tarefa['nome']} - Descrição: {tarefa['desc']} - Data: {tarefa['data']}")
        return True

def apagarTarefa(lsTarefas):
    if verTarefas(lsTarefas):
        nome=input("Remover tarefa pelo nome:\nInforme o Nome da tarefa: ")
        cont =0
        for index, tarefa in enumerate( lsTarefas):
            if nome in tarefa["nome"]:
                removida = lsTarefas.pop(index)
                print(f"TAREFA:: {index+1} - Nome: {removida['nome']} - Descrição: {removida['desc']} - Data: {removida['data']} -- REMOVIDA")
                cont+=1
        if cont < 1:
            print("Tarefa não econtrada!")

def menu(lstTarefas):

    while True:
        op=0
        print("==Menu==:\n\t1-Adicionar Tarefa.\n\t2-Listar Tarefas.\n\t3-Remover Tarefa.\n\t4-Sair")
        op = input("Opção: ").strip()
        if op == '4':
            print("Saindo...")
            break
        elif op == '3':
            apagarTarefa(lstTarefas)
        elif op == '2':
            verTarefas(lstTarefas)
        elif op == '1':
            lstTarefas.append(criaTarefa())
        else:
            print("Opção inválida!")

def main():
    lstTarefas=[]
    menu(lstTarefas)

if __name__ == "__main__":
    main()