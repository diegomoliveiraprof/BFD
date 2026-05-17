"""
Atividade apostila 03 - Introdução ao Python

Crie um programa que peça ao usuário o nome de um aluno e as três notas que ele obteve em uma disciplina, 
junto com o peso de cada uma dessas notas (ou seja, a importância de cada nota na média final). 
O programa deve calcular a média ponderada do aluno e exibir o resultado com uma mensagem personalizada.
"""

nome = input("Nome do estudante: ")
peso_a1 = int(input("Peso da avaliação 1: "))
nota_a1 = int(input("Nota na avaliação 1: "))

peso_a2 = int(input("Peso da avaliação 2: "))
nota_a2 = int(input("Nota na avaliação 2: "))

peso_a3 = int(input("Peso da avaliação 3: "))
nota_a3 = int(input("Nota na avaliação 3: "))

qt_avaliacoes = 3

media = ( (nota_a1*peso_a1) + (nota_a2*peso_a2) + (nota_a3*peso_a3) ) / qt_avaliacoes

print(f"A média final do esudante {nome} é: {media}")