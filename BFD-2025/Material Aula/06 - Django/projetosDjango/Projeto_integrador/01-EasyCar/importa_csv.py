import csv
from aluguel.models import Carro

def importar_carros():
    with open('base_carros.csv', newline='', encoding='utf-8') as csvfile:
        arquivo = csv.DictReader(csvfile)
        for linha in arquivo:
            Carro.objects.create(
                modelo=linha['modelo'],
                placa=linha['placa'],
                ano=int(linha['ano']),
                status=linha['status']
            )
    print("Importação concluída!")

importar_carros()