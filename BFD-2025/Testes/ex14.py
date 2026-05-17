"""
 14 - Uma livraria quer controlar seu estoque usando um dicionário onde as chaves são os títulos dos livros e os valores são a quantidade disponível em estoque.  Implemente um programa com as seguintes funcionalidades:
1. Adicionar um livro ao estoque: o usuário informa o título e a quantidade (se o livro já existir, some a quantidade nova à existente).
2. Remover unidades de um livro: o usuário informa o título e a quantidade a remover; o programa deve atualizar o estoque e avisar se o estoque ficar zerado ou se o livro não existir.
3. Consultar quantidade de um livro: o usuário digita o título e o programa mostra a quantidade disponível ou informa que o livro não está no estoque.
4. Mostrar todos os livros com suas quantidades ordenados alfabeticamente.

5. Sair

"""
def removeLivro(dicEstoque):
    print("==Remove Livro==")

    titulo = input("Titulo: ").lower().strip()
    if titulo not in dicEstoque:
        print("Titulo não cadastrado!")

    else:
        if dicEstoque[titulo] == 0:
            print("Estoque zerado para este titulo!")
        else:
            quantidade = int(input("Quantidade: "))
            if quantidade > dicEstoque[titulo]:
                print(f"Quantidade atual insuficiente: {dicEstoque[titulo]}")
            else:
                dicEstoque[titulo] -= quantidade
                print(f"Quantidade atualizada: {dicEstoque[titulo]}")
    return dicEstoque

def addLivro(dicEstoque):
    print("==Adiciona Livro==")

    titulo = input("Titulo: ").lower().strip()
    quantidade = int( input("Quantidade: "))
    if titulo in dicEstoque:
        dicEstoque[titulo] += quantidade
    else:
        dicEstoque[titulo] = quantidade
    print(dicEstoque)
    return dicEstoque

def menu(dicLivros):
    print("\n==Livraria==")
    
    while True:
        print("1. Adicionar um livro\n2. Remover unidades\n3. Consultar quantidade\n4. Mostar todos\n5. sair")
        op = input("Escolha: ")
        if op == '5':
            print("Saindo..")
            break
        elif op == '4':
            pass
        elif op == '3':
            pass
        elif op == '2':
            dicLivros = removeLivro(dicLivros)
        elif op =='1':
            dicLivros = addLivro(dicLivros)
        else:
            print("Opção inválida")


def main():
    dicLivros={"sherlock":10,"abc":20,"y":1}
   
    menu(dicLivros)

if __name__ == "__main__":
    main()
