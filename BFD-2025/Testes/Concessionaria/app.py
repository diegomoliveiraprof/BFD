"""
Concessionária:

Veiculos:
Motos
Carros

Menu interativo

Manter estoque:
Criar
Editar
Remover

Consultar estoque:

Buscar por marca
Buscar por modelo
"""
from Carro import Carro
from Moto import Moto

def listaEstoque(estCarros,estMotos):
    print(type(estCarros))
    print("==Estoque==")

    print("\n==CARROS==")
    if not estCarros:
        print("Estoque  de carros zerado!")
    else:
        for num, vCarro in enumerate(estCarros,start=1):
            print(f"{num} - Marca: {vCarro.getMarca()} -- Modelo: {vCarro.getModelo()}, quilometragem: {vCarro.getQuilimetro()}, Portas: {vCarro.getPortas()}")

    print("\n==MOTOS==")
    if not estMotos:
        print("Estoque  de Motos zerado!")
    else:
        for vMoto in estCarros:
            print(f"Marca: {vMoto.getMarca()}")
    return 0


def addVeiculo(estoque, tipo):
    print("==Adiciona Veiculo==")
    if tipo == '1':
        novo = Carro(
            input("Marca: "),
            input("Modelo: "), 
            input("Quilometragem: "),
            input("Portas: ")
        )
    else:
        novo = Moto(
            input("Marca: "),
            input("Modelo: "), 
            input("Quilometragem: "),
            input("cilindros: ")
        )
    #print(novo)
    return novo

def subMenu():
    print("Tipo de veiculo:\n1. Carros\n2. Motos: ")
    op = input("Opção: ")
    if op == '1':
        return '1'
    elif op == '2':
        return '2'
    else: 
        print("Opção inválida")
    return '0' 

def menu(estCarros, estMotos):

    while True:
        #print(estCarros)
        #print(estMotos)
        
        print("==Loja==")
        print("1. Adicionar veiculo\n2. Editar veiculo\n3. Remover veiculo\n4. Buscar veiculo\n5. Listar estoque\n6. Sair.")
        op = input("Opção: ").strip()

        if op == '6':
            print("Saindo!!")
            break
        elif op == '5':
            listaEstoque(estCarros,estMotos)
        elif op == '4':
            pass
        elif op == '3':
            pass
        elif op == '2':
            pass
        elif op == '1':
            tipo = subMenu()
            if tipo == '1':
                estCarros.append(addVeiculo(estCarros,tipo))
            elif tipo == '2':
                estMotos.append(addVeiculo(estMotos,tipo))
        else:
            print("Opção inválida!")


def main():
    estCarros=[]
    estMotos=[]

    #estoque inicial
    estCarros.append(Carro('Fiat', 'Uno', 200, 4))
    estCarros.append(Carro("Chevrolet", "Onix", 20201, 4))
    estCarros.append(Carro("Volkswagen", "Gol", 20108, 2))
    estCarros.append(Carro("Toyota", "Yaris", 1022, 4))
    estCarros.append(Carro("Renault", "Sandero", 40000, 4))
    estCarros.append(Carro("Honda", "Civic", 1000, 4))


    menu(estCarros,estMotos)

if __name__ == "__main__":
    main()