import csv
from faker import Faker

fake = Faker('pt_BR')

with open('cadastro_pessoas.csv', 'w', newline='', encoding='utf-8') as csvfile:
    fieldnames = ['nome', 'email', 'telefone', 'cidade']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()

    for _ in range(20):
        writer.writerow({
            'nome': fake.name(),
            'email': fake.email(),
            'telefone': fake.phone_number(),
            'cidade': fake.city(),
        })
