
i=1
maior=0.0
print("="*40)
print("Digite 5 valores")
print("="*40)

while(i<=5):
    n=float(input("Digite o {} valor: \n".format(i)))
    if(n>maior):
        maior=n
    i+=1

print("O maior valor digitado foi {}".format(maior))