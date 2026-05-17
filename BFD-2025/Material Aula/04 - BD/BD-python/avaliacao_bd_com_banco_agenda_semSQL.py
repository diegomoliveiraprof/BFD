"""
Sistema de Gerenciamento de Agenda com PostgreSQL e Python
Este sistema permite cadastrar, listar, buscar, editar e deletar contatos em uma agenda.
Utiliza a biblioteca psycopg2 para interagir com um banco de dados PostgreSQL.  

Substitua os parâmetros de conexão com o banco de dados conforme necessário.
O estudante deve completar os comandos SQL indicados nos métodos da classe AgendaDB.
O código sql para criar a tabela e inserir dados de exemplo está no final do arquivo.
"""

import psycopg2  # Biblioteca para conectar ao banco de dados PostgreSQL

class AgendaDB:
    # Classe responsável por gerenciar os contatos no banco de dados
    def __init__(self):
        # Inicializa a conexão com o banco de dados e o cursor
        self.conn = psycopg2.connect(
            dbname="nome_do_banco",  # substitua pelo nome do seu banco
            user="usuario_do_banco",  # substitua pelo seu usuário
            password="senha_do_banco",  # substitua pela sua senha
            host="endereco_do_servidor",  # substitua pelo endereço do servidor
            port="5432"
        )
        self.cursor = self.conn.cursor()

    def cadastrar(self, nome, telefone, email):        # Adiciona um novo contato na tabela 'contatos'
        self.cursor.execute(
            #O estudante deve substituir pelo seu código aqui
        )
        self.conn.commit()
        print(f"\nContato '{nome}' cadastrado com sucesso!")

    def listar(self):        # Lista todos os contatos cadastrados
        self.cursor.execute(
            #O estudante deve substituir pelo seu código aqui 
        )
        contatos = self.cursor.fetchall()
        if not contatos:
            print("\nNenhum contato na agenda.")
        else:
            print("\nLista de contatos:")
            for nome, telefone, email in contatos:
                print(f"Nome: {nome}, Telefone: {telefone}, Email: {email}")

    def buscar(self, nome):        # Busca um contato pelo nome (case insensitive)
        self.cursor.execute(
            #O estudante deve substituir pelo seu código aqui 
        )
        contato = self.cursor.fetchone()
        if contato:
            print("\nContato encontrado:")
            print(f"Nome: {contato[0]}, Telefone: {contato[1]}, Email: {contato[2]}")
            return contato
        else:
            print(f"\nContato '{nome}' não encontrado.")
            return None

    def editar(self, nome, novoTelefone=None, novoEmail=None):        # Edita telefone e/ou email de um contato existente
        contato = self.buscar(nome)
        if contato:
            if novoTelefone:
                self.cursor.execute(
                    #O estudante deve substituir pelo seu código aqui 
                )
            if novoEmail:
                self.cursor.execute(
                    #O estudante deve substituir pelo seu código aqui  
                )
            self.conn.commit()
            print(f"\nContato '{nome}' atualizado com sucesso!")

    def deletar(self, nome):        # Remove um contato do banco de dados
        contato = self.buscar(nome)
            #O estudante deve substituir pelo seu código aqui 

    
    def fechar(self):        # Fecha a conexão com o banco de dados
        self.cursor.close()
        self.conn.close()


def menu():     # Função principal que exibe o menu e gerencia as operações da agenda
    agenda = AgendaDB()  # Instancia a agenda conectando ao banco
    while True:
        
        print("\n==MENU DA AGENDA==")  
        print("1. Cadastrar contato")
        print("2. Listar contatos")
        print("3. Buscar contato")
        print("4. Editar contato")
        print("5. Deletar contato")
        print("6. Sair")

        opcao = input("Escolha uma opção (1-6): ") 

        if opcao == "1":            # Cadastro de novo contato
            nome = input("Nome: ")
            telefone = input("Telefone: ")
            email = input("Email: ")
            agenda.cadastrar(nome, telefone, email)

        elif opcao == "2":             # Listagem de contatos
            agenda.listar()

        elif opcao == "3":             # Busca de contato por nome
            nome = input("Digite o nome para buscar: ")
            agenda.buscar(nome)

        elif opcao == "4":             # Edição de contato
            nome = input("Digite o nome do contato a editar: ")
            novoTelefone = input("Novo telefone (deixe vazio para manter): ")
            novoEmail = input("Novo email (deixe vazio para manter): ")
            agenda.editar(nome, novoTelefone or None, novoEmail or None)

        elif opcao == "5":             # Remoção de contato
            nome = input("Digite o nome do contato a deletar: ")
            agenda.deletar(nome)

        elif opcao == "6":             # Encerra o programa e fecha a conexão
            print("\nSaindo da agenda...!")
            agenda.fechar()
            break

        else:             # Opção inválida
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":     # Ponto de entrada do programa
    menu()

"""
-- Exemplo de criação da tabela e inserção de dados para testes no PostgreSQL:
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