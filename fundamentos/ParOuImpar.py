
op=bool

while(op):
    n=int(input("digite um numero, caso queira sair digite 0\n"))

    if(n==0):
        print("Finalizando programa....")
        op=False
        break
    else:
        if(n%2==0):
            print("par")
        else:
            print("impar")
