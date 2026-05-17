"""2 - Desenvolva um programa em Python utilizando orientação a objetos para simular o funcionamento de um
carrinho de compras.
Crie uma classe chamada Produto, com atributos privados __nome, __preco __descrição e __quantidade, e
implemente métodos públicos para acessar e modificar esses dados de forma segura (getters e setters).

Em seguida, implemente a classe CarrinhoDeCompras, que armazena uma lista de objetos Produto e oferece
funcionalidades para 
adicionar produtos, 
remover produtos pelo nome, 
calcular o valor total da compra e
exibir os itens do carrinho com suas respectivas informações.

O programa principal deve apresentar um menu interativo no console, permitindo ao usuário realizar
operações como incluir e excluir produtos, visualizar o conteúdo do carrinho e consultar o total da compra.
Utilize boas práticas de encapsulamento e organização orientada a objetos para garantir a integridade dos
dados."""

class Produto:
    def __init__(self, nome, descricao,preco, quantidade):
        #Atributos privados para proteger os dados
        self.__nome = nome
        self.__descricao = descricao
        self.__preco = preco        
        self.__quantidade = quantidade
        
    # --- Getters (Métodos para acessar os valores) ---
    def get_nome(self):
        return self.__nome
    
    def get_descricao(self):
        return self.__descricao
    
    def get_preco(self):
        return self.__preco
    
    
    def get_quantidade(self):
        return self.__quantidade
    

    #--- Setters (Métodos para modificar os valores de forma segura) ---   
    
    
    def set_quantidade(self, nova_quantidade):
        if nova_quantidade >=0:
            self.__quantidade = int(nova_quantidade)
        else:
            print("Erro: A quantidade não pode ser negativa. ")
    
    def set_preco(self, novo_preco):
        if novo_preco > 0:
            self.__preco = float(novo_preco)
        else:
            print("Erro: O preço deve ser um valor positivo.")
    
            