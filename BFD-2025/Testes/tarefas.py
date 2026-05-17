def add_tarefa():
    desc = input("Criando nova tarefa\nDescrição: ")
    status = "Pendente"
    tarefa = {"desc": desc, "status": status}
    tarefa = set_prioridade(tarefa)
    return tarefa

def mostrar_tarefas(lista_tarefas):
    print("\nLista de tarefas:")
    for i, tarefa in enumerate(lista_tarefas):
        print(f"{i + 1}. Descrição: {tarefa['desc']} - Prioridade: {tarefa['prioridade']} - Status: {tarefa['status']}")

def set_prioridade(tarefa):
    print("Digite um valor de prioridade de 1 a 5:")
    valor = int(input("Prioridade: "))
    if 1 <= valor <= 5:
        tarefa["prioridade"] = valor
    else:
        print("\nValor inválido!\nPrioridade definida por padrão com 5.")
        tarefa["prioridade"] = 5
    
    return tarefa                

def altera_status(lista_tarefas):
    if len(lista_tarefas) == 0:
        print("\nNenhuma tarefa para alterar o status.")
        return
    mostrar_tarefas(lista_tarefas)
    indice = int(input("Digite o número da tarefa que deseja alterar o status: ")) - 1
    if 0 <= indice < len(lista_tarefas):
        lista_tarefas[indice] = set_status(lista_tarefas[indice])
    else:
        print("Índice inválido.")

def set_status(tarefa):
    print("Possíveis status:\n\t1. Pendente\n\t2. Concluida")
    valor = int(input("Escolha um status: "))
    if valor == 1:
        tarefa["status"] = "Pendente"
    elif valor == 2:
        tarefa["status"] = "Concluida"
    else:
        print("Valor inválido")
    return tarefa

def menu(lista_tarefas):
    print("\nBem vindo ao gerênciado de tarefas: ")
    print("\nOpções: ")
    print("\t1. Adicionar tarefa")
    print("\t2. Alterar status de tarefa")
    print("\t3. Listar tarefas")
    print("\t4. Sair")
    op = int(input("Escolha uma opção: "))
    if op == 1:
      lista_tarefas.append(add_tarefa())
      lista_tarefas.sort(key=lambda x: x['prioridade'])
 
    elif op == 2:
      altera_status(lista_tarefas)
 
    elif op == 3:
      if len(lista_tarefas) == 0:
        print("\nNenhuma tarefa cadastrada ainda!")
      else:
        mostrar_tarefas(lista_tarefas)
 
    elif op == 4:
      print("Saindo...")
      return False
    else:
      print("\nOpção inválida")
    
    return True

def main():
    lista_tarefas = []
    ''' lista_tarefas = [
      {'desc': 'teste1', 'prioridade': 3, 'status': 'pendente'},
      {'desc': 'teste2', 'prioridade': 1, 'status': 'pendente'},
      {'desc': 'teste3', 'prioridade': 10, 'status': 'pendente'},             
                  ]'''

    while True:
      if not menu(lista_tarefas):
        break
      
  
if __name__ == "__main__":

    main()