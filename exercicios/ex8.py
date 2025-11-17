class Funcionario:
    def __init__(self, nome, cargo, salario):
        self.nome = nome
        self.cargo = cargo
        self.salario = salario

    def aumentar_salario(self, percentual):
      

       
        if percentual > 0:
            aumento = self.salario * (percentual / 100)
            self.salario += aumento
            print(f"📈 Salário de {self.nome} aumentado em {percentual}%. Novo salário: R${self.salario:.2f}")
        else:
            print("Percentual de aumento deve ser positivo.")

    def __str__(self):
        return f"Nome: {self.nome}, Cargo: {self.cargo}, Salário: R${self.salario:.2f}"


print("\n--- EXERCÍCIO 8: GESTÃO DE FUNCIONÁRIOS ---")

f1 = Funcionario("Pedro Silva", "Analista Jr", 3000.00)
print(f"Salário inicial: {f1}")

f1.aumentar_salario(10)

f2 = Funcionario("Ana Souza", "Desenvolvedora Pleno", 6500.00)
print(f"Salário inicial: {f2}")

f2.aumentar_salario(5.5)
print(f"Salário final: {f2}")