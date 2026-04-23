import primo

numero=int(input("Digite um numero inteiro\n"))

if(primo.eh_primo(numero)==True):
    print(f"{numero} é primo")
else:
    print(f"{numero} Não é primo")
