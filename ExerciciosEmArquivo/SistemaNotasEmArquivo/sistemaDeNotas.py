



def adicionarNotaEmArquivo():
    nome=input('Digite o nome do aluno(a): ')

    try:
        nota=float(input('Digite a nota do aluno(a): '))
        with open("notas.txt", "a", encoding="utf-8") as arquivo:
            arquivo.write(f"{nome},{nota}\n")
        print("Dados adicionados com sucesso!")
    except ValueError:
        print("ERROR: Digite Valores Validos!")

def mostrarNotasEmArquivo():
    soma=0
    totAlunos=0

    try:
        with open("notas.txt", "r", encoding="utf-8") as arquivo:
            print("\n-----------------Lista De Nota--------------------\n")
            for linha in arquivo:
                dados=linha.strip().split(",")
                if(len(dados)==2):
                    nome, nota = dados
                    print(f"Nome: {nome} | Nota: {nota}")
                    soma+=float(nota)
                    totAlunos+=1
            if(totAlunos>0):
                media = soma/totAlunos
                print("-"*20)
                print(f"Media Geral Dos Alunos: {media:.2f}")
            else:
                print("Nenhum Aluno")
    except FileNotFoundError:
        print("\n ERROR: o arquivo notas.txt não existe!")


def main():
    while True:
        print("\n1. Adicionar Aluno e Nota")
        print("2. Mostrar Notas e Média")
        print("3. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionarNotaEmArquivo()
        elif opcao == "2":
            mostrarNotasEmArquivo()
        elif opcao == "3":
            print("Saindo do sistema...")
            break
        else:
            print("Opção invalida!")

if __name__ == "__main__":
    main()

