"""Em seguida, implemente a classe CarrinhoDeCompras, que armazena uma lista de objetos Produto e oferece
funcionalidades para 
adicionar produtos, 
remover produtos pelo nome, 
calcular o valor total da compra e
exibir os itens do carrinho com suas respectivas informações.

O programa principal deve apresentar um menu interativo no console, permitindo ao usuário realizar
operações como incluir e excluir produtos, visualizar o conteúdo do carrinho e consultar o total da compra.
Utilize boas práticas de encapsulamento e organização orientada a objetos para garantir a integridade dos
dados."""

from Produto import Produto

class CarrinhoDeCompras:
    
    def __init__(self):
        self.produtos = []
        
    def adicionar_produto(self, produto):
        """Adiciona um produto ao carrinho. Se o produto
        já existir, apenas atualiza a sua quantidade.
        """
        #Verifica se o produto já está no carrinho
        for p in self.produtos:
            if p.get_nome().lower() == produto.get_nome().lower():
                #Se já existe, soma a quantidade
                nova_qtd = p.get_quantidade() + produto.get_quantidade()
                p.set_quantidade(nova_qtd)
                print(f"Quantidade do produto '{produto.get_nome()}' atualizada.")
                return #Encerra o método aqui
        
        #Se não existir, adiciona o novo produto à lista
        self.produtos.append(produto)
        print(f"Produto '{produto.get_nome()}' adicionado ao carrinho.")

    def remover_produto(self, nome_produto):
        """
        Remove um produto do carrinho pelo seu nome.
        """
        produto_para_remover = None
        for p in self.produtos:
            if p.get_nome().lower() == nome_produto.lower():
                produto_para_remover = p
                break

        if produto_para_remover:
            self.produtos.remove(produto_para_remover)
            print(f"Produto '{nome_produto}' removido com sucesso.")
        else:
            print(f"Produto '{nome_produto}'não encontrado no carrinho.")
            
    def listar_produtos(self):
        """
        Exibe todos os produtos no carrinho com seus detalhes
        """
        if not self.produtos:
            print("\nO carrinho de compras está vazio.")
            return
        
        print("\n--- Produtos no Carrinho ---")
        for p in self.produtos:
            subtotal = p.get_preco() * p.get_quantidade()
            print(
                f"Nome: {p.get_nome()} | "
                f"Descrição: {p.get_descricao()} | "
                f"Preço Unitário: R$ {p.get_preco():.2f} | "
                f"Quantidade: {p.get_quantidade()} | "
                f"Subtotal: R$ {subtotal:.2f}"
            )
        print("----------------------------")
        
    def calcular_valor_total(self):
        """
        Calcula e retorna o valor total de todos os 
        produtos no carrinho.
        """
        total = 0.0
        for p in self.produtos:
            total += p.get_preco() * p.get_quantidade()
        return total
    

# --- Bloco de Execução Principal (Interface do Usuário) ---
if __name__ == "__main__":
    carrinho = CarrinhoDeCompras()

    while True:
        print("\n ===== MENU DO CARRINHO DE COMPRAS =====")
        print("1. Adicionar produto")
        print("2. Remover produto")
        print("3. Listar produtos no carrinho")
        print("4. Ver valor total da compra")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            try:
                nome = input("Digite o nome do produto: ")
                descricao = input("Digite a descrição do produto: ")
                preco = float(input("Digite o preço do produto: "))
                quantidade = int(input("Digite a quantidade: "))

                if preco <= 0 or quantidade <= 0:
                    print("Erro: Preço e quantidade devem ser valores positivos")
                    continue

                novo_produto = Produto(nome, descricao, preco, quantidade)
                carrinho.adicionar_produto(novo_produto)
            except ValueError:
                print("Erro: Entrada inválida para preço ou quantidade. Use apenas números.")

        elif opcao == '2':
            nome = input("Digite o nome do produto que deseja remover: ")
            carrinho.remover_produto(nome)
        
        elif opcao == '3':
            carrinho.listar_produtos()

        elif opcao == '4':
            total = carrinho.calcular_valor_total()
            print(f"\nO VALOR TOTAL DA COMPRA É: R$ {total:.2f}")
        
        elif opcao == '5':
            print("Obrigado por usar o sistema. Volte sempre!")
            break

        else:
            print("Opção inválida. Por favor, tente novamente.")
    
    
        
    