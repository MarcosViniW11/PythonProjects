
def criarTarefa():
    nome=str(input("Digite o nome da tarefa: "))
    prazo=str(input("Digite o prazo da tarefa: "))
    feito=False

    try:
        with open("tarefa.txt","a",encoding="utf-8") as arquivo:
            arquivo.write(f"{nome};{prazo};{feito}\n")
        print("Arquivo salvo")
    except FileNotFoundError:
        print("Arquivo nao Encontrado")

def ListarTarefas():
    try:
        with open("tarefa.txt","r",encoding="utf-8") as arquivo:
            for linha in arquivo:
                dados=linha.strip().split(";")
                if(len(dados)==3):
                    nome,prazo,feito=dados
                    print(f"Nome Da Tarefa: {nome} | Prazo:{prazo} | Feito? : {feito}")
    except FileNotFoundError:
        print("Arquivo nao Encontrado")

def MarcarTarefaComConcluido():
    nomeT = str(input("Digite Exatamente o nome da tarefa: "))
    tarefas_atualizadas=[]
    encontrada=False
    try:

        with open("tarefa.txt","r",encoding="utf-8") as arquivo:
            for linha in arquivo:
                dados=linha.strip().split(";")
                if(len(dados)==3):
                    nome,prazo,feito=dados
                    if nome==nomeT:
                        feito="True"
                        encontrada=True
                    tarefas_atualizadas.append(f"{nome};{prazo};{feito}\n")

            if encontrada:
                with open("tarefa.txt","w",encoding="utf-8") as arquivo:
                    arquivo.writelines(tarefas_atualizadas)
                print(f"Tarefa {nomeT} Marcada Como Concluida!")
            else:
                print("Tarefa não encontrada.")

    except FileNotFoundError:
        print("Arquivo nao Encontrado")

def removerTarefa():
    nomeT = str(input("Digite Exatamente o nome da tarefa que deseja remover: ")).strip()
    tarefas_restantes = []
    encontrada = False

    try:
        with open("tarefa.txt","r",encoding="utf-8") as arquivo:
            for linha in arquivo:
                dados=linha.strip().split(";")
                if(len(dados)==3):
                    nome=dados[0]
                    if(nome!=nomeT):
                        tarefas_restantes.append(linha)
                    else:
                        encontrada=True
            if encontrada:
                with open("tarefa.txt","w",encoding="utf-8") as arquivo:
                    arquivo.writelines(tarefas_restantes)
                print(f"Tarefa {nomeT} removido com sucesso!")
            else:
                print("Tarefa Não Encontrada.")
    except FileNotFoundError:
        print("Arquivo nao Encontrado")

def main():

    while True:
        print("1 - Criar Tarefas")
        print("2 - Listar Tarefas")
        print("3 - Marcar Tarefa como Concluido")
        print("4 - Remover Tarefa")
        print("5 - Sair")

        op= int(input("Digite sua opcao: "))
        if(op==1):
            criarTarefa()
        elif(op==2):
            ListarTarefas()
        elif(op==3):
            MarcarTarefaComConcluido()
        elif(op==4):
            removerTarefa()
        elif(op==5):
            break

if __name__ == "__main__":
    main()