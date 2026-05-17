# Avaliação 1 - python básico

Avaliação 1 - conteúdo: Python básico e Git / GitHub.

## Descrição

O estudante deve escolher um exercício desta lista para resolver. 

 - O estudante deverá desenvolver seu código na sala, sem auxílio de inteligências artificiais.
 - O estudante pode consultar o material das aulas e a documentação das ferramentas.
 - Em todos os casos, a solução deve envolver funções.
 - Após finalizar o código, o estudante informará ao professor que está pronto para realizar os testes.
 - O professor poderá pedir alterações e ou explicações sobre o código durante a avaliação.
 - Após a avaliação pelo professor, o estudante deverá fazer o upload do código para o GitHub e enviar o endereço do repositório via NEAD.
 - Até metade do valor da avaliação será para o teste de execução do código e apresentação dos resultados.
 - Até metade do valor da avaliação será para a qualidade do código, onde se levará em consideração itens como:
    - legibilidade;
    - organização;
    - uso de comentários;
    - uso de funções. Dentre outros.


## Lista de exercícios:

1 - O custo ao consumidor de um carro novo é a soma do custo de fábrica com a porcentagem do distribuidor e dos impostos (aplicados ao custo de fábrica). 
Supondo que a porcentagem do distribuidor seja de 8% do preço de fábrica e os impostos de 20% do preço de fábrica, fazer um programa em Python para ler o 
custo de fábrica de um carro e imprimir, o preço de fábrica, o valor do imposto, o valor da porcentagem do distribuidor custo e ao consumidor. Usar funções.


2 - Faça um programa que peça o tamanho de um arquivo para download (em MB) e a velocidade de um link de Internet (em Mbps), calcule e informe o tempo aproximado de download do arquivo usando este link (em minutos). Tempo é igual ao tamanho em MB multiplicado por 8, dividido pelo link e dividido por 60. Usar funções.

3 - Elabore um programa em Python que leia as duas notas de prova (P1 e P2) e 
duas notas de trabalho (T1 e T2) e posteriormente exiba a mensagem ‘Aprovado’ 
ou ‘Não aprovado’ dependendo dos valores obtidos, conforme as regras de cálculo definidas a seguir:

 - Média de provas: MP = (P1 + P2)/2
 - Média de trabalhos: MT = (T1 + T2)/2
 - Média final: MF = 0,6MP + 0,4MT
 - Situação:
    - Se MF ≥ 6,0 → aprovado
    - Se MF < 6,0 → não aprovado
Usar funções.

4 - Faça um programa em Python que simula as operações de um banco. O programa deve apresentar um menu com as seguintes opções:
1. Depositar (O programa deve pedir o valor a ser depositado e somá-lo ao saldo)
2. Sacar (O programa deve pedir o valor a ser sacado e subtrair do saldo, desde que o valor seja menor ou igual ao saldo disponível)
3. Consultar Saldo (O programa deve exibir o saldo atual)
4. Sair (O programa termina)

O programa deve manter um saldo inicial de R$ 200.00 e permitir ao usuário realizar operações até que ele escolha a opção "Sair". Usar funções.

5 - Uma livraria quer controlar seu estoque usando um dicionário onde as chaves são os títulos dos livros e os valores são a quantidade disponível em estoque.  
Implemente um programa com as seguintes funcionalidades:
1. Adicionar um livro ao estoque: o usuário informa o título e a quantidade (se o livro já existir, some a quantidade nova à existente).
2. Remover unidades de um livro: o usuário informa o título e a quantidade a remover; o programa deve atualizar o estoque e avisar se o estoque ficar zerado ou se o livro não existir.
3. Consultar quantidade de um livro: o usuário digita o título e o programa mostra a quantidade disponível ou informa que o livro não está no estoque.
4. Mostrar todos os livros com suas quantidades ordenados alfabeticamente.
5. Sair
