import csv
from cadpessoas.models import Pessoas

with open('cadastro_pessoas.csv', newline='', encoding='utf-8') as csvfile:
    arquivo = csv.DictReader(csvfile)
    for row in arquivo:
        Pessoas.objects.create(
            nome=row['nome'],
            email=row['email'],
            telefone=row['telefone'],
            cidade=row['cidade']
        )
