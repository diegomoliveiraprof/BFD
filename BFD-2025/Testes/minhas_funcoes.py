def cadastrar_alunos():
    alunos = []
    for i in range(3):
        nome = input(f"Digite o nome do aluno {i+1}: ")
        nota1 = float(input("Nota 1: "))
        nota2 = float(input("Nota 2: "))
        aluno = {
            "nome": nome,
            "notas": [nota1, nota2]
        }
        
        alunos.append(aluno)
    
    
    return alunos

def mostrar_medias(alunos):
    print("\nMÉDIAS DOS ALUNOS:")
    for aluno in alunos:
        media = sum(aluno["notas"]) / len(aluno["notas"])
        print(f"{aluno['nome']}: {media:.2f}")

def main():
    turma = cadastrar_alunos()
    print("Lista bruta de dicionarios\n",turma)
    mostrar_medias(turma)

if __name__ == "__main__":
    main()


