
class ProdutoSimples:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

class Pedido:
    def __init__(self):
        self.produtos = [] 

    def adicionar_produto(self, produto):
        self.produtos.append(produto)
        print(f"Adicionado: {produto.nome}")

    def listar_produtos(self):
        print("Produtos no Pedido:")
        for produto in self.produtos:
            print(f"- {produto.nome} (R${produto.preco:.2f})")

    def calcular_valor_total(self):
        total = 0
        for produto in self.produtos:
            total += produto.preco
        return total

# Teste
print("\n--- EXERCÍCIO 4: SISTEMA DE PEDIDOS (COMPOSIÇÃO) ---")


p1 = ProdutoSimples("Monitor", 800.00)
p2 = ProdutoSimples("Teclado Mecânico", 350.50)
p3 = ProdutoSimples("Mouse Pad", 50.00)


meu_pedido = Pedido()


meu_pedido.adicionar_produto(p1)
meu_pedido.adicionar_produto(p2)
meu_pedido.adicionar_produto(p3)

meu_pedido.listar_produtos()

valor_final = meu_pedido.calcular_valor_total()
print(f"Valor Total do Pedido: R${valor_final:.2f}")