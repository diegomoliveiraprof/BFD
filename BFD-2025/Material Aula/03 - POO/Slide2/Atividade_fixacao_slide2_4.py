"""
Atividade de Fixação - Slide 2.4
4 -  Criar um código que recebe um CPF digitado pelo usuário e valida 
se ele tem 11 dígitos numéricos. Tratar erros de entrada como letras, símbolos ou tamanho incorreto.
"""
class Verifica():

    def VerificaCPF(self):
        try:
            cpf = input("Digite o CPF apenas números: ")
            if not cpf.isdigit():
                raise Exception("Digite apenas números")
            elif not len(cpf) == 11:
                raise Exception("Digite os 11 dígitos")
            print("Formato correto!")
        except Exception as e:
            print("Erro: ", e)



v=Verifica()

v.VerificaCPF()