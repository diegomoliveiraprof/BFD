import os 
def adicionar():
            descricao = input("Informe a descrição da tarefa: ")

            while True:
                prioridade = int(input("Informe o nível de prioridade da tarefa (de 1 a 5, onde 1 é a prioridade mais alta): "))
                
                if prioridade < 1 or prioridade > 5:
                    print("Erro! Nível de prioridade inválido.")
                else: 
                    break

            status = "Pendente"

            dicionario = {
                "descricao": descricao,
                "prioridade": prioridade,
                "status": status,
                }
            
            tarefas.append(dicionario)
            print("\nTarefa adicionada com sucesso!")
            os.system("PAUSE")
            os.system("cls")

def listar():
    global tarefas
    tarefas = sorted(tarefas, key = lambda dicionario: dicionario["prioridade"])
    os.system("cls")
    for indice, tarefa in enumerate(tarefas, start = 1):
        print(f"Tarefa {indice} - {tarefa["descricao"]}:\nPrioridade: {tarefa["prioridade"]}\nStatus: {tarefa["status"]}")
        print()
        os.system("pause")
        os.system("cls")

def concluir():
    num = int(input("Informe o número da tarefa que deseja concluir: "))
    tarefas[num - 1].update(status = "Concluído")

    print("Tarefa marcada como concluída!")
    os.system("pause")
    os.system("cls")



def main():
    tarefas = []
    while True: 
        while True: 
            print("\n------ MENU ------")
            print()
            print("1. Adicionar tarefa")
            print("2. Listar tarefas")
            print("3. Marcar tarefa como concluída")
            print("4. Sair do programa")
            print("\n")
            
            option = int(input("Selecione a opção desejada: "))
            
            if option not in [1, 2, 3, 4]:
                print("Erro! Insira um valor válido.")
            else: 
                break

        match option:
            case 1:
                adicionar()
            case 2:
                listar()
            case 3:
                concluir()
            case 4:
                print("Saindo...")
                break

main()