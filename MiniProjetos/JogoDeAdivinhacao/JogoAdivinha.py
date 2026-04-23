import random

def gerarNumero():
    numero=random.randint(1,100)
    return numero


def main():

    print("-" * 20)
    print("Jogo Da Adivinhação")
    print("-" * 20)
    print("Gerando numero...")
    while True:
        numero=gerarNumero()
        numeroEscolha=int(input("Digite um numero de 1 a 100: "))

        if numeroEscolha==numero:
            print("Parabens Você acertou... finalizando programa....\n")
            break
        else:
            if numeroEscolha>numero:
                print("Um numero menor...")
            elif numeroEscolha<numero:
                print("Um numero maior...")

if __name__=="__main__":
    main()
