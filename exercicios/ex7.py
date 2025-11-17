class Livro:
    def __init__(self, titulo, autor, disponivel=True):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = disponivel 


    def __str__(self):
        status = "Disponível" if self.disponivel else "Emprestado"
        return f"'{self.titulo}' por {self.autor} ({status})"

class Biblioteca:
    def __init__(self):
        self.lista_livros = []

    def adicionar_livro(self, livro):
   
        self.lista_livros.append(livro)
        print(f"📚 Livro adicionado: {livro.titulo}")

    def emprestar_livro(self, titulo):
      
        for livro in self.lista_livros:
            if livro.titulo == titulo:
                if livro.disponivel:
                    livro.disponivel = False
                    print(f"✅ Livro '{titulo}' emprestado com sucesso.")
                    return
                else:
                    print(f"❌ Livro '{titulo}' já está emprestado.")
                    return
        print(f"⚠️ Livro '{titulo}' não encontrado na biblioteca.")
    
    def devolver_livro(self, titulo):
   
        for livro in self.lista_livros:
            if livro.titulo == titulo and not livro.disponivel:
                livro.disponivel = True
                print(f"🔄 Livro '{titulo}' devolvido com sucesso.")
                return
        print(f"⚠️ Livro '{titulo}' não encontrado ou já disponível.")


    def listar_disponiveis(self):

        disponiveis = [str(livro) for livro in self.lista_livros if livro.disponivel]
        
        print("\n--- LIVROS DISPONÍVEIS ---")
        if disponiveis:
            for livro_str in disponiveis:
                print(f"- {livro_str}")
        else:
            print("Nenhum livro disponível no momento.")

# Teste
print("--- EXERCÍCIO 7: SISTEMA DE BIBLIOTECA ---")
bib = Biblioteca()

livro1 = Livro("POO Essencial", "Dev Master")
livro2 = Livro("Git para Iniciantes", "Code Guy")

bib.adicionar_livro(livro1)
bib.adicionar_livro(livro2)

bib.listar_disponiveis()

# Simulações
bib.emprestar_livro("POO Essencial")
bib.emprestar_livro("POO Essencial")

bib.devolver_livro("POO Essencial")
bib.listar_disponiveis()