
## Atividade de Fixação - Slide 3.3

## Descrição
Crie um código para demonstrar a composição de cliente e  carrinho de compras.
produto tem nome e preço.
carrinho tem lista de produtos.
cliente tem nome e carrinho.
Carrinho deve ser criado dentro da classe cliente.
Ao final exiba os produtos e seus valores e o total da compra.


## Solução
```python

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

class Carrinho:
    def __init__(self):
        self.produtos = []

    def adicionar_produto(self, nome, preco): #Composição de Produto dentro de Carrinho
        prod = Produto(nome, preco)
        self.produtos.append(prod)

    def calcular_total(self):
        return sum(produto.preco for produto in self.produtos)

class Cliente:
    def __init__(self, nome):
        self.nome = nome
        self.carrinho = Carrinho() #Composição de Carrinho dentro de Cliente

    def exibir_compra(self):
        print(f"Cliente: {self.nome}")
        print("Produtos no carrinho:")
        for produto in self.carrinho.produtos:
            print(f"- {produto.nome}: R$ {produto.preco:.2f}")
        total = self.carrinho.calcular_total()
        print(f"Total da compra: R$ {total:.2f}")

```
## Testes
```python
cliente = Cliente("Fulano")
cliente.carrinho.adicionar_produto("Camisa", 10.90)
cliente.carrinho.adicionar_produto("Calça", 100.00)
cliente.carrinho.adicionar_produto("Tênis", 200.00)
cliente.exibir_compra()

