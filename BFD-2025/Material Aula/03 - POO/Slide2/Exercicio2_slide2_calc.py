class Calculadora:
    def __init__(self):
        self.num1 = False
        self.num2 = False

    def setValores(self):
        try: 
            self.num1 = float (input("1º Valor: "))
            self.num2 = float (input("2º Valor: "))
            return True
        except ValueError:
            print("Valor inválido, digite um numero!")
            return False

    def soma(self):
        if self.setValores():
            return self.num1 + self.num2
    
    def subtrai(self):
        if self.setValores():
            return self.num1 - self.num2

    def multiplica(self):
        if self.setValores():
           return self.num1 * self.num2
    
    def divide(self):
        if self.setValores():
            try:
                return self.num1 / self.num2
                
            except ZeroDivisionError:
                print("Erro! Divisão por Zero!")

        
    
    def menu(self):
        
        while True:
            resultado = None
            print("==Calculadora==")

            print("1. Soma\n2. Subtração\n3. Multiplicação\n4. Divisão\n5. Sair")
            op = input("Opção: ")

            if op == '1':
                print('==Soma==')
                resultado = self.soma()
            elif op == '2':
                print('==Subtrai==')
                resultado = self.subtrai()
            elif op == '3':
                print('==Multiplica==')
                resultado = self.multiplica()
            elif op == '4':
                print('==Divide==')
                resultado = self.divide()
            elif op == '5':
                print("Saindo..!")
                break
            else:
                print("Valor incorreto!")
            if resultado != None:
                print(f"Resultado: {resultado}")



calc = Calculadora()

calc.menu()