"""
Lista de exercícios pyhton introdução:

4 - Elabore um programa em Python que leia as duas notas de prova (P1 e P2) e 
duas notas de trabalho (T1 e T2) e posteriormente exiba a mensagem ‘Aprovado’ 
ou ‘Não aprovado’ dependendo dos valores obtidos, conforme as regras de cálculo definidas a seguir:

    • Média de provas: MP = (P1 + P2)/2
    • Média de trabalhos: MT = (T1 + T2)/2
    • Média final: MF = 0,8MP + 0,2MT
    • Situação:
        ◦ Se MF ≥ 6,0 → aprovado
        ◦ Se MF < 6,0 → não aprovado

"""
def pegaNotas(lista):
    for i in range(2):
        lista.append(float(input(f"Nota {i+1}: ")))
    return lista

def medias(nProvas, nTrabalhos):
    mediaProvas = sum(nProvas)/len(nProvas)
    mediaTrabalhos = sum(nTrabalhos)/len(nTrabalhos)
    mFinal = (mediaProvas*0.8) + (mediaTrabalhos*0.2)
    return mFinal

def testaMedia(mf):
    if mf < 6:
        return "Reprovado"
    else:
        return "Aprovado"

def main():
    provas=[]
    trabalhos=[]
    print("Notas das provas: ")
    provas= pegaNotas(provas)
    print("Notas dos trabalhos: ")
    trabalhos= pegaNotas(trabalhos)
    mediaFinal = medias(provas,trabalhos)
    situação = testaMedia(mediaFinal)
    print(f"Media final: {mediaFinal:.2f}\nA situação do estudante é: {situação}")
    
if __name__ == "__main__":
    main()