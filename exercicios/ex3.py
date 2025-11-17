class Usuario:
    def __init__(self, nome, email, senha):
        self.nome = nome
        self.email = email
        self.senha = senha 

    def autenticar(self, email_login, senha_login):
        if self.email == email_login and self.senha == senha_login:
            return True 
        else:
            return False 

# Teste
print("\n--- EXERCÍCIO 3: CADASTRO DE USUÁRIOS ---")
usuario1 = Usuario("Alice", "alice@exemplo.com", "senha123")
usuario2 = Usuario("Bob", "bob@exemplo.com", "segredo456")

# Teste 1: Login correto para Alice
if usuario1.autenticar("alice@exemplo.com", "senha123"):
    print(f"Login de {usuario1.nome}: Válido.")
else:
    print(f"Login de {usuario1.nome}: Inválido.")

# Teste 2: Login incorreto para Bob
if usuario2.autenticar("bob@exemplo.com", "senha_errada"):
    print(f"Login de {usuario2.nome}: Válido.")
else:
    print(f"Login de {usuario2.nome}: Inválido.")