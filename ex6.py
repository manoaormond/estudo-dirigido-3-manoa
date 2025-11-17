
class Jogador:
    def __init__(self, nome, saldo=0.0):
        self.nome = nome
        self.saldo = saldo
        self.itens = []

    def adicionar_saldo(self, valor):
    
        self.saldo += valor


...

class Pagamento:

    def __init__(self, usuario, valor, status="Pendente"):
        self.usuario = usuario
        self.valor = valor
        self.status = status

    def processar(self):
      
        if self.status == "Pendente":
       
            self.usuario.adicionar_saldo(self.valor) 
            
       
            self.status = "Processado"
            print(f"🎉 Pagamento de R${self.valor:.2f} processado para {self.usuario.nome}.")
            print(f"Status atualizado: {self.status}.")
        else:
            print(f"O pagamento já está {self.status}.")

# Teste
print("\n--- EXERCÍCIO 6: SISTEMA DE PAGAMENTOS (INTERAÇÃO) ---")
user = Jogador("MarketingDev", 50.00)

print(f"Saldo inicial de {user.nome}: R${user.saldo:.2f}")


pagamento_recarga = Pagamento(user, 200.00)


pagamento_recarga.processar() 


print(f"Saldo final de {user.nome}: R${user.saldo:.2f}")