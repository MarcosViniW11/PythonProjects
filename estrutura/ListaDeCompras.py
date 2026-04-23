
lista=[]

while True:
    op=input("Digite \n0-para sair\n1-adicionar item\n2-remover item\n3-listar\n")

    if(op=="1"):
        item=input("Digite o item que deseja adicionar: ")
        lista.append(item)
        print(f"'{item}' adicionado com sucesso")
    elif(op=="2"):
        item=input("Digite o item que deseja remover: ")
        lista.remove(item)
        print(f"'{item}' removido com sucesso")
    elif(op=="3"):
        for i,item in enumerate(lista,1):
            print(f"{i}. {item}")
    elif(op=="0"):
        break
    else:
        print("Opcao invalida!")