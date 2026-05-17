import csv
from livros.models import Livro, Autor

# Abre o arquivo 'base_livros.csv' em modo leitura, com encoding UTF-8 e sem processamento de novas linhas
with open('base_livros.csv', newline='', encoding='utf-8') as csvfile:
    arquivo = csv.DictReader(csvfile)  # cria um leitor de CSV que mapeia cada linha para um dicionário
    for linha in arquivo:
        # Obtém ou cria o Autor com base no nome fornecido na coluna 'autor'
        autor, _ = Autor.objects.get_or_create(nome=linha['autor'])
        # Atualiza um Livro existente com o mesmo ISBN ou cria um novo se não existir
        Livro.objects.update_or_create(
            isbn=linha['isbn'],                   # chave única para identificar o livro
            defaults={
                'titulo': linha['titulo'],        # título do livro vindo do CSV
                'autor': autor,                 # relaciona o autor obtido/criado acima
                'paginas': int(linha['paginas']), # converte número de páginas para inteiro
                'ano_publicacao': int(linha['ano_publicacao']),  # converte ano para inteiro
            }
        )

# Imprime confirmação ao término da importação
print('Importação concluída!')