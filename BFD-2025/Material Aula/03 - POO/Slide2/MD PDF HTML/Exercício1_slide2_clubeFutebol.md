# Execício Slide 2

# Comando
Exercício 1 Slide2.

Exercício 1  Criação de Classes e Herança

Você foi contratado para desenvolver um sistema para gerenciar informações e estatísticas dos clubes participantes da Copa do Mundo de 
Clubes da FIFA. Para isso, implemente uma classe abstrata chamada ClubeParticipante com os atributos nome, pais, confederacao, ranking_fifa, 
gols_marcados e vitorias, incluindo um método concreto exibir_dados() para mostrar os dados do clube, 
e métodos abstratos calcular_desempenho() — que deve calcular um índice baseado na fórmula específica da confederação 
(para clubes da UEFA: desempenho = vitórias × 3 + gols marcados × 0,5; para clubes da CONMEBOL: desempenho = vitórias × 3 + gols marcados × 0,7) 
— e gerar_relatorio_tecnico(), que deve exibir as informações básicas do clube junto com o desempenho calculado. 
Crie duas subclasses concretas, ClubeUEFA e ClubeCONMEBOL, que implementem esses métodos de acordo com as regras definidas, 
e teste a aplicação criando instâncias de cada tipo, demonstrando o uso de abstração, herança, e polimorfismo em Python.


## Solução
```python
from abc import ABC, abstractmethod

class ClubeParticipante(ABC):

    def __init__(self, nome, pais, confederacao, rankingFifa, golsMarcados, vitorias):
        self.nome = nome
        self.pais = pais
        self.confederacao = confederacao
        self.rankingFifa = rankingFifa      
        self.golsMarcados = golsMarcados
        self.vitorias = vitorias

    def exibirDados(self):
        print(f"Nome: {self.nome}")
        print(f"País: {self.pais}")
        print(f"Confederação: {self.confederacao}")
        print(f"Ranking FIFA: {self.rankingFifa}")
        print(f"Gols Marcados: {self.golsMarcados}")
        print(f"Vitórias: {self.vitorias}")

    @abstractmethod
    def calcularDesempenho(self):
        pass

    @abstractmethod
    def gerarRelatorioTecnico(self):
        pass

class ClubeUEFA(ClubeParticipante):
     
    def calcularDesempenho(self):
        return (self.vitorias * 3 + self.golsMarcados) * 0.5

    def gerarRelatorioTecnico(self):
        print(f"Relatório Técnico do Clube UEFA {self.nome}:")
        self.exibirDados()
        print(f"Desempenho: {self.calcularDesempenho()}")   

class ClubeCONMEBOL(ClubeParticipante):

    def calcularDesempenho(self):
        return (self.vitorias * 3 + self.golsMarcados) * 0.7

    def gerarRelatorioTecnico(self):
        print(f"Relatório Técnico do Clube CONMEBOL {self.nome}:")
        self.exibirDados()
        print(f"Desempenho: {self.calcularDesempenho()}")



```

## Testando



```python
timeUEFA = ClubeUEFA("Time UEFA", "França", "UEFA", 1, 30, 10)
timeUEFA.gerarRelatorioTecnico()

timeCONMEBOL = ClubeCONMEBOL("Time CONMEBOL", "Brasil", "CONMEBOL", 2, 25, 8)
timeCONMEBOL.gerarRelatorioTecnico()
```
