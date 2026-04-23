

class Contato:

    def __init__(self,identificator,nome,numero,email,endereco):
        self.identificator=identificator
        self.nome=nome
        self.numero=numero
        self.email=email
        self.endereco=endereco

    def mostrar(self):
        print(f"ID:{self.identificator} || Nome:{self.nome}\n")


class Arquivo:

    def abrirArquivo(self):
        ident=int(input("Digite Um Id"))
        nome=str(input("Digite o nome do arquivo"))

        try:
            with open("contatos.txt","a",encoding="utf-8") as arq:
                arq.write(f"ID:{ident} ; Nome:{nome}\n")
                print("Arquivo salvo")
        except:
            print("Algo deu errado")