# Avaliação 2 - python orientação a objetos

Avaliação 2 - conteúdo: Python Orientação a Objetos.

## Descrição

O estudante deve escolher um exercício desta lista para resolver. 

 - O estudante deverá desenvolver seu código na sala, sem auxílio de inteligências artificiais.
 - O estudante pode consultar o material das aulas e a documentação das ferramentas.
 - Em todos os casos, a solução deve envolver orientação a objetos.
 - Após finalizar o código, o estudante informará ao professor que está pronto para realizar os testes.
 - O professor poderá pedir alterações e ou explicações sobre o código durante a avaliação.
 - Após a avaliação pelo professor, o estudante deverá fazer o upload do código para o GitHub e enviar o endereço do repositório via NEAD.
 - Até metade do valor da avaliação será para o teste de execução do código e apresentação dos resultados.
 - Até metade do valor da avaliação será para a qualidade do código, onde se levará em consideração itens como:
    - legibilidade;
    - organização;
    - uso de comentários;
    - uso de conceitos de POO. Dentre outros.


## Lista de exercícios:

1 - Implemente uma classe Residencia que contenha diversos cômodos, representados por objetos da classe Comodo. Cada cômodo deve possuir um nome (como sala, cozinha, banheiro) e uma área em metros quadrados.

Os objetos da classe Comodo devem ser criados exclusivamente dentro da classe Residencia, caracterizando uma relação de composição. Eles não devem ser acessados ou modificados diretamente fora da Residencia.

A classe Residencia deve possuir um método para calcular a área total da residência, somando as áreas de todos os seus cômodos.
Crie um programa com menu interativo no console que permita ao usuário criar uma Residencia, adicionar cômodos, visualizar os cômodos existentes, calcular e exibir a área total da Residencia, e encerrar o programa.

---

2 - Desenvolva um programa em Python utilizando orientação a objetos para simular o funcionamento de um carrinho de compras.


Crie uma classe chamada Produto, com atributos privados __nome, __preco __descrição e __quantidade, e implemente métodos públicos para acessar e modificar esses dados de forma segura (getters e setters).


Em seguida, implemente a classe CarrinhoDeCompras, que armazena uma lista de objetos Produto e oferece funcionalidades para adicionar produtos, remover produtos pelo nome, calcular o valor total da compra e exibir os itens do carrinho com suas respectivas informações.


O programa principal deve apresentar um menu interativo no console, permitindo ao usuário realizar operações como incluir e excluir produtos, visualizar o conteúdo do carrinho e consultar o total da compra.


Utilize boas práticas de encapsulamento e organização orientada a objetos para garantir a integridade dos dados.

---

3 - Implemente um programa em Python utilizando orientação a objetos para simular a impressão de documentos.


Crie uma classe Documento com atributos privados título, conteúdo e tipo, onde o tipo pode representar categorias como "relatório", "carta", "artigo", entre outros. 

Implemente métodos públicos para acessar essas informações de forma segura.


Em seguida, implemente uma classe Impressora com o método imprimir, que recebe um objeto da classe Documento e exibe suas informações na tela. A impressora deve apenas utilizar o documento no momento da impressão, sem manter uma referência permanente a ele, caracterizando uma relação de dependência.


O programa principal deve apresentar um menu interativo no console que permita ao usuário criar documentos com diferentes tipos, visualizar seus conteúdos por meio da impressora e encerrar o programa.


Utilize encapsulamento para proteger os dados dos documentos e boas práticas de organização orientada a objetos.



