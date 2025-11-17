# 1
produto_a = {
    "nome": "Caderno",
    "quantidade": 20,
    "preco": 15.00
}

# 2. Funções (separadas dos dados)
def adicionar_estoque(produto, qtd):

    produto["quantidade"] += qtd
    print(f"Estoque atualizado de {produto['nome']}: {produto['quantidade']}")

def remover_estoque(produto, qtd):

    if produto["quantidade"] >= qtd:
        produto["quantidade"] -= qtd
        print(f"Estoque atualizado de {produto['nome']}: {produto['quantidade']}")
    else:
        print(f"Erro: Quantidade insuficiente em estoque de {produto['nome']}.")

def valor_total(produto):

    total = produto["quantidade"] * produto["preco"]
    return total

# 3. Teste
print("--- EXERCÍCIO 1: FUNÇÕES SOLTAS ---")
adicionar_estoque(produto_a, 5) 
remover_estoque(produto_a, 2)    
total_a = valor_total(produto_a) 
print(f"Valor total em estoque de {produto_a['nome']}: R${total_a:.2f}")