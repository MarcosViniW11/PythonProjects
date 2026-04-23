from contextlib import nullcontext

n1=float(input("Digite o primeiro valor: "))
n2=float(input("Digite o segundo valor: "))

res=float


op=int(input("1-somar\n2-subtrair\n3-multiplicar\n4-dividir\n5-sair\n"))

if(op==1):
    res=n1+n2
    print("A soma entre {} e {} vale {}".format(n1,n2,res))
if(op==2):
    res=n1-n2
    print("a subtracao entre {} e {} vale {}".format(n1,n2,res))
if(op==3):
    res=n1*n2
    print("a multiplicao entre {} e {} vale {}".format(n1,n2,res))
if(op==4):
    if(n1==0 or n2==0):
        print("Não é possivel dividir por zero")
        res=nullcontext
    else:
        res=(n1/n2)
if(op==5):
    print("Finalizando programa....")