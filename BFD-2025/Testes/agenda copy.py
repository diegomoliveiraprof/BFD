"""
Faça um programa em python para cadastro de agenda. 
O programa deve utilizar dicionários para cadastrar os contatos, usando como chaves, nome, endereço, e-mail e telefone. Os dicionários devem ser guardados em uma lista.
O menu deve oferecer as seguintes opções: 
1. Adicionar contato - deve verificar se o contato já existe antes de adicionar.
2. Editar contato - deve solicitar o nome de um contato, verificar sua existência e solicitar que o usuário entre com os dados do contato novamente, menos o nome.
3. Buscar contato - deve solicitar o nome de um contato e mostrar os dados.
4. Listar contatos - deve listar os contatos em ordem alfabética.
5. Remover contato - deve remover um contato existente.
6. Sair.
Usar funções.
"""
def buscarContato(agenda):
    print("\n==Buscar Contato==")
        
    if not agenda:
        print("Nem um contato cadastrado!")
    else:
        nome = input("Nome: ").lower().strip().title()
        teste =False
        for item in agenda:
            if nome in item['nome']:
                print("Contato contato encontrado")
                for chave, valor in item.items():
                    print(f"{chave} : {valor}")
                
                teste = True
        
        if not teste:
            print("Contato não encontrado!")

            
def editarConato(agenda):
    print("\n==Editar Contato==")
        
    if not agenda:
        print("Nem um contato cadastrado!")
    else:
        nome = input("Nome: ").lower().strip().title()
        teste =False
        for item in agenda:
            if nome in item['nome']:
                print("Contato contato encontrado")
                print(f"Nome: {nome}")
                item['end'] = input("Endereço: ").lower().strip().title()
                item['email'] = input("E-mail: ").lower().strip().title()
                item['fone'] = input("Telefone: ").lower().strip().title()
                teste = True
        
        if not teste:
            print("Contato não encontrado!")


"""def addContato(agenda):
    print("\n==Add Contato==")
    nome = input("Nome: ").lower().strip()

    for item in agenda:
        if nome in item['nome']:
            print("Contato já cadastrado!")
            return
        
    end =  input("Endereço: ").lower().strip()
    email = input("E-mail: ").lower().strip()
    fone = input("Telefone: ").lower().strip()
    
    contato = {
        "nome":nome,
        "end":end,
        "email": email,
       "fone": fone
    }
    agenda.append(contato)
"""
def addContato(agenda):
    print("\n==Add Contato==")
    nome = input("Nome: ").lower().strip().title()
    
    if not buscaContato(agenda,nome):
        contato = {
            'End': input("Endereço: ").lower().strip(),
            'Email': input("E-mail: ").lower().strip(),
            'Fone': input("Telefone: ").lower().strip()
        }
        return contato
    else:
        print("Contato já cadastrado!")

def buscaContato(agenda, nome):
    for contato in agenda:
        if nome in contato['Nome']:
            return contato
        else:
            return False


def menu(agenda):
    print("\n==Menu==")

    while True:
        print("1. Adicionar contato\n2. Editar contato\n3. Buscar contato\n4. Listar contatos\n5. Remover contato\n6 .sair")
        op = input("Opção: ")

        if op == '1':
            agenda.append(addContato(agenda))
            print(agenda)

        elif op  == '2':
            editarConato(agenda)
            #print(agenda)
        elif op == '3':
            buscarContato(agenda)
        elif op == '4':
            pass
        elif op == '5':
            pass
        elif op == '6':
            print("Saindo...")
            break
        else:
            print("Opção inválida!")



def main():
    agenda = [ 
        {'Nome': 'Diego', 'End': 'Santa Maria', 'Email': 'diego@ual.com', 'Fone': '954216502'},
        {'Nome': 'Larissa', 'End': 'Asa Norte', 'Email': 'larissa@exemplo.com', 'Fone': '981234567'},
        {'Nome': 'Carlos', 'End': 'Taguatinga', 'Email': 'carlos@exemplo.com', 'Fone': '992345678'},
        {'Nome': 'Fernanda', 'End': 'Guará', 'Email': 'fernanda@exemplo.com', 'Fone': '993456789'},
        {'Nome': 'João', 'End': 'Plano Piloto', 'Email': 'joao@exemplo.com', 'Fone': '994567890'}
    ]
    menu(agenda)



if __name__ == "__main__":
    main()