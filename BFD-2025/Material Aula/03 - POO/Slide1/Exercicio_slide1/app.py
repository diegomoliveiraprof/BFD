"""
Crie um sistema para gerenciar contas de uma biblioteca. Implemente uma classe Livro, com atributos como título, 
autor e um identificador único (ID), sendo que todos devem ser privados. A classe deve conter um construtor para 
inicializar os dados e métodos públicos para acessar (get) e modificar (set) os atributos, respeitando o encapsulamento. 
Em seguida, crie uma classe Usuario, com atributos como nome, número de matrícula (privado) e uma lista de livros emprestados.
Adicione métodos públicos para realizar empréstimos e devoluções de livros, garantindo que a matrícula seja acessada e modificada 
apenas por métodos da própria classe. 
"""
from Usuario import Usuario
from Livro import Livro


def devolveLivro(listUsuarios):
    print("==Devolve Livro==")
    nome = input("Nome usuario: ")
    usuario = buscaUsuario(listUsuarios,nome)

    if usuario:
        print(f"Usuário: {usuario.nome} - Mat: {usuario.getMatricula()}")
        titulo = input("Livro: ")
        livros = usuario.getEmprestimos()

        for livro in livros:
            if livro.getTitulo() == titulo:
                usuario.devolver(livro)
                print(f"{titulo} - REMOVIDO!")
                return
    
        print("Livro não encontrado")

    else:
        print("Usuário não encontrado")


def emprestaLivro(listUsuarios):
    print("==Empresta Livro==")
    nome = input("Nome usuario: ")
    usuario = buscaUsuario(listUsuarios,nome)

    if usuario:
        print(f"Usuário: {usuario.nome} - Mat: {usuario.getMatricula()}")
        novoLivro = Livro(input("Titulo: "),
                          input("Autor: ")
                          )
        usuario.emprestar(novoLivro)
    else:
        print("Usuário não encontrado")

def mostraUsuario(listUsuarios):
    print("==Buscar Usuario==")
    nome = input("Nome usuario: ")
    usuario = buscaUsuario(listUsuarios,nome)
    if usuario:
        print(f"Usuário: {usuario.nome} - Mat: {usuario.getMatricula()}")
        
        livros = usuario.getEmprestimos()
        #print(livros)
        if livros:
            for livro in livros:
                print(f"Livro: {livro.getTitulo()} - Autor: {livro.getAutor()} - ID: {livro.getID()}")
        else:
            print("Sem empréstimos")
    else:
        print("Usuario não encontrado!")


def buscaUsuario(lista, nome):
    for usuario in lista:
        if usuario.nome == nome:
            return usuario
    return False
    


def menu(listUsuarios):
    while True:
        print("\n==Menu==")

        print("1. Empréstimo\n2. Devolução\n3. Buscar usuário\n4. Sair")
        op = input("Opção: ")

        if op == '4':
            print ("Saindo...")
            break
        elif op == '3':
            mostraUsuario(listUsuarios)
        elif op == '2':
            devolveLivro(listUsuarios)
        elif op == '1':
            emprestaLivro(listUsuarios)
        else:
            print("Opção inválida!")

def criaUsuariosLivros(listUsuarios):
    
    livro1 = Livro('bla','Zé')
    livro2 = Livro('Turma da Mônica Almanaque','Maurício de Souza')
    usuario1 = Usuario('Fulano',1234)
    usuario1.emprestar(livro1)
    usuario1.emprestar(livro2)

    listUsuarios.append(usuario1)

    listUsuarios.append(Usuario('Siclano',5678))

def main():
    listUsuarios = []

    criaUsuariosLivros(listUsuarios)

    menu(listUsuarios)

if __name__ == "__main__":
    main()