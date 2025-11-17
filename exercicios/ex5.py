class Jogador:
    def __init__(self, nome, saldo):
        self.nome = nome
        self.saldo = saldo
        self.itens = [] 

    def adicionar_saldo(self, valor):
    
        if valor > 0:
            self.saldo += valor
            print(f"💰 Saldo de {self.nome} adicionado: R${valor:.2f}. Saldo atual: R${self.saldo:.2f}")
        else:
            print("Valor inválido para adição.")

    def comprar_item(self, item, preco):
        if self.saldo >= preco:
            self.saldo -= preco
            self.itens.append(item)
            print(f"✅ {self.nome} comprou '{item}' por R${preco:.2f}. Saldo restante: R${self.saldo:.2f}")
        else:
            print(f"❌ {self.nome} não pode comprar '{item}'. Saldo (R${self.saldo:.2f}) insuficiente para R${preco:.2f}.")

# Teste
print("--- EXERCÍCIO 5: GESTÃO DE USUÁRIOS DE JOGO ---")
player = Jogador("Heroi007", 100.00)

# Adicionando saldo
player.adicionar_saldo(50.00)

# Tentativa de compra bem-sucedida
player.comprar_item("Espada Épica", 120.00)

# Tentativa de compra falha (saldo insuficiente)
player.comprar_item("Armadura Lendária", 80.00)

print(f"\nItens de {player.nome}: {player.itens}")