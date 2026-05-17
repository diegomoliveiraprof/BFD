"""
Lista de exercícios pyhton introdução:
14 - Uma livraria quer controlar seu estoque usando um dicionário onde as chaves são os títulos dos livros e os valores são a quantidade disponível em estoque.  
Implemente um programa com as seguintes funcionalidades:
1. Adicionar um livro ao estoque: o usuário informa o título e a quantidade (se o livro já existir, some a quantidade nova à existente).
2. Remover unidades de um livro: o usuário informa o título e a quantidade a remover; o programa deve atualizar o estoque e avisar se o estoque ficar zerado ou se o livro não existir.
3. Consultar quantidade de um livro: o usuário digita o título e o programa mostra a quantidade disponível ou informa que o livro não está no estoque.
4. Mostrar todos os livros com suas quantidades ordenados alfabeticamente.
5. Sair
"""
def addLivro(dicEstoque):
    print("\n== Adicionando livros ==")
    titulo = input("Titulo: ").strip().lower().title()
    quant = int(input("Quantidade a Adicionar: "))

    if quant < 0:
        print("Valor inválido")
    elif titulo in dicEstoque.keys():
        print(f"Estoque anterior: {dicEstoque[titulo]}")
        dicEstoque[titulo] = dicEstoque[titulo]+quant
        print(f"Estoque atualizado: {dicEstoque[titulo]}")
    else:
        dicEstoque[titulo] = quant
        print(f"Estoque atualizado: {dicEstoque[titulo]}")

def removeLivro(dicEstoque):
    print("\n== Removendo ==")
    titulo = input("Titulo: ").strip().lower().title()

    if titulo in dicEstoque.keys():
        if dicEstoque[titulo] == 0:
            print(f"Estoque de {titulo} zerado!")
        else:
            quant = int(input("Quantidade a Remover: "))
            if quant < 0:
                print("Valor inválido")
            elif  dicEstoque[titulo] < quant:
                print(f"Quantidade em estoque insuficiente: {dicEstoque[titulo]}")
            else:    
                print(f"Estoque anterior: {dicEstoque[titulo]}")
                dicEstoque[titulo] = dicEstoque[titulo]-quant
                print(f"Estoque atualizado: {dicEstoque[titulo]}")
                if dicEstoque[titulo] == 0:
                    print(f"Estoque de {titulo} zerado!")
    else:
        print("Título não encontrado!")

def consultarQuantidade(dicEstoque):
    print("\n== Consulta ==")
    titulo = input("Titulo: ").strip().lower().title()   
    if titulo in dicEstoque.keys():
        print(f"Livro: {titulo}\nQuantidade: {dicEstoque[titulo]}")
    else:
        print("Livro não econtrado!")

def listarTodos(dicEstoque):
    print("\n== Listar todos ==")
    dicOrdenado = dict( sorted(dicEstoque.items()) )
    print("Título : Quantidade")
    for tit, quan in dicOrdenado.items():
        print(tit," : ", quan) 

def menu(dicEstoque):
    
    while True:
        print("\n== Menu ==\n1. Adicionar livro.\n2. Remover unidades de livro\n3. Consultar quantidade\n4. Listar todos\n5. Sair")
        op = 0
        op = input("Ecolha a opção: ").strip()

        if op =='5':
            print("Saindo...")
            break
        elif op == '4':
            listarTodos(dicEstoque)
        elif op == '3':
            consultarQuantidade(dicEstoque)
        elif op == '2':
            removeLivro(dicEstoque)
        elif op == '1':
            addLivro(dicEstoque)
        else:
            print ("Escolha inválida")

def main():
    dicEstoque={"Sherlock Um Estudo Em Vermelho":10,"Agatha":20,"Blah":2}

    menu(dicEstoque)

if __name__ == "__main__":
    main()