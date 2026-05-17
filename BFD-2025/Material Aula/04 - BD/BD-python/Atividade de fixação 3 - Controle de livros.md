# Atividade de fixação 3 - Controle de livros.

Sistema de Gerenciamento de Biblioteca com PostgreSQL e Python

* Este sistema permite cadastrar, listar, buscar, editar e deletar livros em uma biblioteca.

* Utiliza a biblioteca `psycopg2` para interagir com um banco de dados PostgreSQL.

* Substitua os parâmetros de conexão com o banco de dados conforme necessário.

* O estudante deve completar os comandos SQL indicados nos métodos da classe BibliotecaDB.   

* O código SQL para criar a tabela e inserir dados de exemplo está no final do arquivo.



## Código em python



```python
import psycopg2  # Biblioteca para conectar ao banco de dados PostgreSQL

class BibliotecaDB:
    def __init__(self):
        self.conn = psycopg2.connect(
            dbname="biblioteca",      # substitua pelo nome do seu banco
            user="postgres",          # substitua pelo seu usuário
            password="sua_senha",     # substitua pela sua senha
            host="localhost",         # ou outro endereço do servidor
            port="5432"
        )
        self.cursor = self.conn.cursor()

    def cadastrar(self, titulo, autor, ano, editora):
        self.cursor.execute(
            "INSERT INTO livros (titulo, autor, ano_publicacao, editora) VALUES (%s, %s, %s, %s)",
            (titulo, autor, ano, editora)
        )
        self.conn.commit()
        print(f"\nLivro '{titulo}' cadastrado com sucesso!")

    def listar(self):
        self.cursor.execute("SELECT titulo, autor, ano_publicacao, editora FROM livros")
        livros = self.cursor.fetchall()
        if not livros:
            print("\nNenhum livro cadastrado.")
        else:
            print("\nLista de livros:")
            for titulo, autor, ano, editora in livros:
                print(f"Título: {titulo}, Autor: {autor}, Ano: {ano}, Editora: {editora}")

    def buscar(self, titulo):
        self.cursor.execute(
            "SELECT titulo, autor, ano_publicacao, editora FROM livros WHERE LOWER(titulo) = LOWER(%s)",
            (titulo,)
        )
        livro = self.cursor.fetchone()
        if livro:
            print("\nLivro encontrado:")
            print(f"Título: {livro[0]}, Autor: {livro[1]}, Ano: {livro[2]}, Editora: {livro[3]}")
            return livro
        else:
            print(f"\nLivro '{titulo}' não encontrado.")
            return None

    def editar(self, titulo, novoAutor=None, novoAno=None, novaEditora=None):
        livro = self.buscar(titulo)
        if livro:
            if novoAutor:
                self.cursor.execute(
                    "UPDATE livros SET autor = %s WHERE LOWER(titulo) = LOWER(%s)",
                    (novoAutor, titulo)
                )
            if novoAno:
                self.cursor.execute(
                    "UPDATE livros SET ano_publicacao = %s WHERE LOWER(titulo) = LOWER(%s)",
                    (novoAno, titulo)
                )
            if novaEditora:
                self.cursor.execute(
                    "UPDATE livros SET editora = %s WHERE LOWER(titulo) = LOWER(%s)",
                    (novaEditora, titulo)
                )
            self.conn.commit()
            print(f"\nLivro '{titulo}' atualizado com sucesso!")

    def deletar(self, titulo):
        livro = self.buscar(titulo)
        if livro:
            self.cursor.execute(
                "DELETE FROM livros WHERE LOWER(titulo) = LOWER(%s)",
                (titulo,)
            )
            self.conn.commit()
            print(f"\nLivro '{titulo}' removido com sucesso!")

    def fechar(self):
        self.cursor.close()
        self.conn.close()


def menu():
    biblioteca = BibliotecaDB()
    while True:
        print("\n== MENU DA BIBLIOTECA ==")
        print("1. Cadastrar livro")
        print("2. Listar livros")
        print("3. Buscar livro")
        print("4. Editar livro")
        print("5. Deletar livro")
        print("6. Sair")

        opcao = input("Escolha uma opção (1-6): ")

        if opcao == "1":
            titulo = input("Título: ")
            autor = input("Autor: ")
            ano = input("Ano de publicação: ")
            editora = input("Editora: ")
            biblioteca.cadastrar(titulo, autor, ano, editora)

        elif opcao == "2":
            biblioteca.listar()

        elif opcao == "3":
            titulo = input("Digite o título para buscar: ")
            biblioteca.buscar(titulo)

        elif opcao == "4":
            titulo = input("Digite o título do livro a editar: ")
            novoAutor = input("Novo autor (deixe vazio para manter): ")
            novoAno = input("Novo ano (deixe vazio para manter): ")
            novaEditora = input("Nova editora (deixe vazio para manter): ")
            biblioteca.editar(titulo, novoAutor or None, novoAno or None, novaEditora or None)

        elif opcao == "5":
            titulo = input("Digite o título do livro a deletar: ")
            biblioteca.deletar(titulo)

        elif opcao == "6":
            print("\nSaindo da biblioteca...")
            biblioteca.fechar()
            break

        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
```



## Criação da estrutura no banco



```sql
-- Exemplo de criação da tabela no PostgreSQL:
CREATE TABLE livros (
    id SERIAL PRIMARY KEY,
    titulo VARCHAR(150) NOT NULL,
    autor VARCHAR(100),
    ano_publicacao INTEGER,
    editora VARCHAR(100)
);

-- Exemplo de inserção de dados:

INSERT INTO livros (titulo, autor, ano_publicacao, editora) VALUES

('Dom Casmurro', 'Machado de Assis', 1899, 'Editora Garnier'),

('O Pequeno Príncipe', 'Antoine de Saint-Exupéry', 1943, 'Reynal & Hitchcock'),

('Capitães da Areia', 'Jorge Amado', 1937, 'Companhia das Letras'),

('1984', 'George Orwell', 1949, 'Secker & Warburg'),

('A Revolução dos Bichos', 'George Orwell', 1945, 'Penguin Books');
```