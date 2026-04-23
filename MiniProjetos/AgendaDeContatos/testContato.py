import random

def gerarID():
    while True:
        ident = random.randint(1,10)
        if(verificarIdDisponivel(ident)):
            return ident

def verificarIdDisponivel(identificator):
    disponivel = True
    try:
        with open("contatos.txt", "r", encoding="utf-8") as arq:
            for linha in arq:
                dados=linha.strip().split(";")
                if(len(dados)==4):
                    ident,nome,email,telefone=dados
                    if(identificator==int(ident)):
                        disponivel = False
        return(disponivel)
    except FileNotFoundError:
        print("Arquivo Não Encontrado")


def abrirArquivo():
    ident = gerarID()       #int(input("Digite Um Id "))
    nome = str(input("Digite o nome do Contato "))
    email = str(input("Digite o Email do Contato "))
    telefone = str(input("Digite o Telefone do Contato "))

    try:
        with open("contatos.txt", "a", encoding="utf-8") as arq:
            arq.write(f"{ident};{nome};{email};{telefone}\n")
            print("Arquivo salvo")
    except:
        print("Algo deu errado")

def mostrarContatos():
    try:
        with open("contatos.txt", "r", encoding="utf-8") as arq:
            for linha in arq:
                dados=linha.strip().split(";")
                if(len(dados)==4):
                    ident,nome,email,telefone=dados
                    print(f"ID:{ident}; Nome:{nome}; Email:{email}; Telefone:{telefone}")
    except FileNotFoundError:
        print("Arquivo Não Encontrado")

def BuscarContatos():
    try:
        identificator = int(input("Digite O ID do Contato que procura: "))
        with open("contatos.txt", "r", encoding="utf-8") as arq:
            for linha in arq:
                dados=linha.strip().split(";")
                if(len(dados)==4):
                    ident,nome,email,telefone=dados
                    identificat=int(ident)
                    if(identificator==identificat):
                        print("Contato encontrado:\n")
                        print(f"ID:{ident}; Nome:{nome}; Email:{email}; Telefone:{telefone}")
    except FileNotFoundError:
        print("Aquivo Não Encontrado")


def main():

    while True:
        print("1 - Adicionar Contato")
        print("2 - Listar Contatos")
        print("3 - Buscar Contato")

        op=int(input("Digite sua opcao: "))
        if(op==1):
            abrirArquivo()
        elif(op==2):
            mostrarContatos()
        elif(op==3):
            BuscarContatos()

if __name__ == "__main__":
    main()