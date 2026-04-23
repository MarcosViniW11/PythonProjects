
class Livro:

    def __init__(self,titulo,autor,disponivel=True):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = disponivel

    def mostrarDetalhes(self):
        print(f"Titulo: {self.titulo} | Autor: {self.autor} | Disponivel? : {self.disponivel}")

    def emprestarLivro(self):
        self.disponivel = False
        print(f"Livro: {self.titulo} emprestado com sucesso!")

    def devolverLivro(self):
        self.disponivel = True
        print(f"Livro: {self.titulo} devolvido com sucesso!")