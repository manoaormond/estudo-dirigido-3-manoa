# 2. Refatorando com POO
class Produto:
    def __init__(self, nome, quantidade, preco):
        self.nome = nome           # Atributo
        self.quantidade = quantidade # Atributo
        self.preco = preco         # Atributo

    def adicionar(self, qtd):
        self.quantidade += qtd
        print(f"Estoque atualizado de {self.nome}: {self.quantidade}")

    def remover(self, qtd):
        if self.quantidade >= qtd:
            self.quantidade -= qtd
            print(f"Estoque atualizado de {self.nome}: {self.quantidade}")
        else:
            print(f"Erro: Quantidade insuficiente em estoque de {self.nome}.")

    def valor_total(self):
        total = self.quantidade * self.preco
        return total

print("\n--- EXERCÍCIO 2: REFATORANDO COM POO ---")
produto_b = Produto("Caneta", 50, 2.50)

produto_b.adicionar(10)
produto_b.remover(5)
total_b = produto_b.valor_total()
print(f"Valor total em estoque de {produto_b.nome}: R${total_b:.2f}")