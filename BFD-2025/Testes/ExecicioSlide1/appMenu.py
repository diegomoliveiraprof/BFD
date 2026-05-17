"""
VERSÃO COM MENU

Exercício Slide1.
Crie um sistema para gerenciar contas de uma biblioteca. 
Implemente uma classe Livro, com atributos como título, autor e um identificador único (ID), sendo que todos devem ser privados. 
A classe deve conter um construtor para inicializar os dados e métodos públicos para acessar (get) e modificar (set) os atributos, respeitando o encapsulamento. 
Em seguida, crie uma classe Usuario, com atributos como nome, número de matrícula (privado) e uma lista de livros emprestados. 
Adicione métodos públicos para realizar empréstimos e devoluções de livros, garantindo que a matrícula seja acessada e modificada apenas por métodos. 

Criar menu interativo
1. Listar usuários
2. Listar livros
3. Emprestar livro
4. Devolver livro
5. Listar livros emprestados
6. Sair


"""
from Usuarios import Usuarios
from Livros import Livros

def dadosIniciais():
    # Criando os livros
    lsLivros = [
        Livros("Maurício de Souza", "Almanaque da Mônica"),
        Livros("Jô Soares","As Esganadas"),
        Livros("Aurélio", "Dicionário"),
        Livros("Machado de Assis", "Memórias Póstumas de Brás Cubas"),
        Livros("Clarice Lispector", "A Hora da Estrela"),
        Livros("George Orwell", "1984"),
        Livros("Monteiro Lobato", "O Sítio do pica-pau Amarelo"),
        Livros("Cecília Meireles", "Ou Isto ou Aquilo")
    ]

    # Criando usuários
    lsUsuarios=[
        Usuarios('Fulano',20231000),
        Usuarios("Ana Beatriz", 20231001),
        Usuarios("Carlos Eduardo", 20231002),  
        Usuarios("Fernanda Lima", 20231003)
    ]

    # Criando empréstimos para testes
    # Usuário na posição 0 da lista lsUsuraios é "Fulano"
    lsUsuarios[0].emprestaLivros(lsLivros[0])
    lsUsuarios[0].emprestaLivros(lsLivros[1])
    lsUsuarios[0].emprestaLivros(lsLivros[2])
    return lsLivros, lsUsuarios
# =========================================================================================

def buscaUsuario(lsUsuarios):
    nome = input("Nome usuario: ")
    for usuario in lsUsuarios:
        if usuario.nome.lower() == nome.lower():
            return usuario
    return False

def buscaLivro(lsLivros):
    titulo = input("Titulo livro: ")
    for livro in lsLivros:
        if livro.getTitulo().lower() == titulo.lower():
            return livro
    return False

def emprestarLivro(lsLivros, lsUsuarios):
    print("==Emprestar Livro==")
    usuario = buscaUsuario(lsUsuarios)
    if not usuario:
        print("Usuario não encontrado")
    else:
        print(f"Usuário: {usuario.nome}")
        livro = buscaLivro(lsLivros)
        if not livro:
            print("Livro não encontrado")
        else:        
            if usuario.emprestaLivros(livro):
                print("Empréstimo registrado!")
            else:
                print("Este usuário já está com este livro!")

def devolverLivro(lsLivros, lsUsuarios):
    print("==Devolver Livro==")
    usuario = buscaUsuario(lsUsuarios)
    if not usuario:
        print("Usuario não encontrado")
    else:
        print(f"Usuário: {usuario.nome}\nEmpréstimos:")
        if usuario.listaEmprestimos():
            livro = buscaLivro(lsLivros)
            if not livro:
                print("Livro não encontrado")
            else:        
                if usuario.devolveLivros(livro):
                    print(f"Livro: {livro.getTitulo()} - Devolvido")
                else:
                    print("Ocorreu um erro!")

def listarItens(listaItens):
    if listaItens:
        for item in listaItens:
            print(item)
    else:
        print("Não existem entradas a serem listadas")

def listarEmprestimos(lsUsuarios):
    print("==Empréstimos==")
    usuario = buscaUsuario(lsUsuarios)
    if not usuario:
        print("Usuario não encontrado")
    else:
        usuario.listaEmprestimos()


        
def menu(lsLivros, lsUsuarios):
    while True:
        print("\n==Menu==")
        print("1. Listar usuários \n2. Listar livros \n3. Emprestar livro \n4. Devolver livro \n5. Listar livros emprestados \n6. Sair")
        op = input("Escolha Opção: ")

        if op == '6':
            print("Saindo..!")
            break
        elif op == '5':
            listarEmprestimos(lsUsuarios)
        elif op == '4':
            devolverLivro(lsLivros, lsUsuarios)
        elif op == '3':
            emprestarLivro(lsLivros, lsUsuarios)
        elif op == '2':
            print("\nLista de Livros:")
            listarItens(lsLivros)
        elif op == '1':
            print("\nLista de Usuários:")
            listarItens(lsUsuarios)
        else:
            print("\nOpção incorreta!")

def main():
   lsLivros, lsUsuarios = dadosIniciais()

   menu(lsLivros, lsUsuarios)

main()







    


