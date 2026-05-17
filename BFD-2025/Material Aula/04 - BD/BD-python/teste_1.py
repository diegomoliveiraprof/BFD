class Documento:
    #construtor de classe
    def __init__(self, titulo, conteudo, tipo): 
        self.titulo = titulo
        self.conteudo = conteudo       #Armazena tudo(titulo, conteudo, relatorio, carta...)
        self.tipo = tipo

    #Metodo  para mostrar os dados do documento
    def exibirDados(self):
        print(f"Título: {self.titulo}")
        print(f"Tipo: {self.tipo}")
        print(f"Conteúdo: {self.conteudo}")

# class que representa uma impressora
class Impressora:
    def imprimir(self, documento):
        print("\n=== Impressão de Documento ===")
        documento.exibirDados()
        print("==============================\n") # tipo de cabeçalho impressora


# Programa principal
def main():
    titulo = input("Digite o título do documento: ")
    conteudo = input("Digite o conteúdo do documento: ")
    tipo = input("Digite o tipo (relatório, carta, artigo...): ")

    doc = Documento(titulo, conteudo, tipo) # cria o documento
    impressora = Impressora() # cria a impressora
    impressora.imprimir(doc) # imprime o documento


if __name__ == "__main__":
     main()