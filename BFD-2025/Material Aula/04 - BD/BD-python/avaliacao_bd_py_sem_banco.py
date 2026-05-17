class Contato:
    def __init__(self, nome, telefone, email):
        self.__nome = nome
        self.__telefone = telefone
        self.__email = email
    
    def getNome(self):
        return self.__nome
    
    def atualizar(self, telefone=None, email=None):
        if telefone:
            self.__telefone = telefone
        if email:
            self.__email = email

    def detalhar(self):
        return f"Nome: {self.__nome}, Telefone: {self.__telefone}, Email: {self.__email}"


class Agenda:
    def __init__(self):
        self.contatos = []

    def cadastrar(self, nome, telefone, email):
        contato = Contato(nome, telefone, email)
        self.contatos.append(contato)
        print(f"\nContato '{nome}' cadastrado com sucesso!")

    def listar(self):
        if not self.contatos:
            print("\nNenhum contato na agenda.")
        else:
            print("\nLista de contatos:")
            for contato in self.contatos:
                print(contato.detalhar())

    def buscar(self, nome):
        for contato in self.contatos:
            if contato.getNome().lower() == nome.lower():
                print("\nContato encontrado:")
                print(contato.detalhar())
                return contato
        print(f"\nContato '{nome}' não encontrado.")
        return None

    def editar(self, nome, novoTelefone=None, novoEmail=None):
        contato = self.buscar(nome)
        if contato:
            contato.atualizar(novoTelefone, novoEmail)
            print(f"\nContato '{nome}' atualizado com sucesso!")
            print(contato.detalhar())

    def deletar(self, nome):
        contato = self.buscar(nome)
        if contato:
            self.contatos.remove(contato)
            print(f"\nContato '{nome}' removido com sucesso!")

def carga_inicial(agenda):
    contatos = [
        ("Ana Souza", "99999-1111", "ana.souza@email.com"),
        ("Bruno Lima", "98888-2222", "bruno.lima@email.com"),
        ("Carla Mendes", "97777-3333", "carla.mendes@email.com"),
        ("Daniel Rocha", "96666-4444", "daniel.rocha@email.com"),
        ("Eduarda Silva", "95555-5555", "eduarda.silva@email.com")
    ]
    for nome, telefone, email in contatos:
        agenda.cadastrar(nome, telefone, email)

def menu():
    agenda = Agenda()
    carga_inicial(agenda)
    while True:
        print("\n==MENU DA AGENDA==")
        print("1. Cadastrar contato")
        print("2. Listar contatos")
        print("3. Buscar contato")
        print("4. Editar contato")
        print("5. Deletar contato")
        print("6. Sair")

        opcao = input("Escolha uma opção (1-6): ")

        if opcao == "1":
            nome = input("Nome: ")
            telefone = input("Telefone: ")
            email = input("Email: ")
            agenda.cadastrar(nome, telefone, email)

        elif opcao == "2":
            agenda.listar()

        elif opcao == "3":
            nome = input("Digite o nome para buscar: ")
            agenda.buscar(nome)

        elif opcao == "4":
            nome = input("Digite o nome do contato a editar: ")
            novoTelefone = input("Novo telefone (deixe vazio para manter): ")
            novoEmail = input("Novo email (deixe vazio para manter): ")
            agenda.editar(nome, novoTelefone or None, novoEmail or None)

        elif opcao == "5":
            nome = input("Digite o nome do contato a deletar: ")
            agenda.deletar(nome)

        elif opcao == "6":
            print("\nSaindo da agenda...!")
            break

        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
