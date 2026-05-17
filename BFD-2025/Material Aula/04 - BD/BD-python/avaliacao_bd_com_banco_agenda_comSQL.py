"""
Sistema de Gerenciamento de Agenda com PostgreSQL e Python
Este sistema permite cadastrar, listar, buscar, editar e deletar contatos em uma agenda.
Utiliza a biblioteca psycopg2 para interagir com um banco de dados PostgreSQL.  

Substitua os parâmetros de conexão com o banco de dados conforme necessário.
O estudante deve completar os comandos SQL indicados nos métodos da classe AgendaDB.
O código sql para criar a tabela e inserir dados de exemplo está no final do arquivo.
"""

import psycopg2

class AgendaDB:
    def __init__(self):
        self.conn = psycopg2.connect(
            dbname="postgres",
            user="postgres",
            password="aluno",
            host="localhost",
            port="5432"
        )
        self.cursor = self.conn.cursor()

    def cadastrar(self, nome, telefone, email):
        self.cursor.execute(
            "INSERT INTO contatos (nome, telefone, email) VALUES (%s, %s, %s)",
            (nome, telefone, email)
        )
        self.conn.commit()
        print(f"\nContato '{nome}' cadastrado com sucesso!")

    def listar(self):
        self.cursor.execute("SELECT nome, telefone, email FROM contatos")
        contatos = self.cursor.fetchall()
        if not contatos:
            print("\nNenhum contato na agenda.")
        else:
            print("\nLista de contatos:")
            for nome, telefone, email in contatos:
                print(f"Nome: {nome}, Telefone: {telefone}, Email: {email}")

    def buscar(self, nome):
        self.cursor.execute(
            "SELECT nome, telefone, email FROM contatos WHERE LOWER(nome) = LOWER(%s)",
            (nome,)
        )
        contato = self.cursor.fetchone()
        if contato:
            print("\nContato encontrado:")
            print(f"Nome: {contato[0]}, Telefone: {contato[1]}, Email: {contato[2]}")
            return contato
        else:
            print(f"\nContato '{nome}' não encontrado.")
            return None

    def editar(self, nome, novoTelefone=None, novoEmail=None):
        contato = self.buscar(nome)
        if contato:
            if novoTelefone:
                self.cursor.execute(
                    "UPDATE contatos SET telefone = %s WHERE LOWER(nome) = LOWER(%s)",
                    (novoTelefone, nome)
                )
            if novoEmail:
                self.cursor.execute(
                    "UPDATE contatos SET email = %s WHERE LOWER(nome) = LOWER(%s)",
                    (novoEmail, nome)
                )
            self.conn.commit()
            print(f"\nContato '{nome}' atualizado com sucesso!")

    def deletar(self, nome):
        contato = self.buscar(nome)
        if contato:
            self.cursor.execute(
                "DELETE FROM contatos WHERE LOWER(nome) = LOWER(%s)",
                (nome,)
            )
            self.conn.commit()
            print(f"\nContato '{nome}' removido com sucesso!")

    def fechar(self):
        self.cursor.close()
        self.conn.close()


def menu():
    agenda = AgendaDB()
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
            agenda.fechar()
            break

        else:
            print("\nOpção inválida. Tente novamente.")
if __name__ == "__main__":
    menu()

"""
CREATE TABLE contatos (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    telefone VARCHAR(20),
    email VARCHAR(100)
);


INSERT INTO contatos (nome, telefone, email) VALUES
('Ana Souza', '99999-1111', 'ana.souza@email.com'),
('Bruno Lima', '98888-2222', 'bruno.lima@email.com'),
('Carla Mendes', '97777-3333', 'carla.mendes@email.com'),
('Daniel Rocha', '96666-4444', 'daniel.rocha@email.com'),
('Eduarda Silva', '95555-5555', 'eduarda.silva@email.com');

"""