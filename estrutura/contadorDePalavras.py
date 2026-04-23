frase=input("Digite uma frase: ")

palavras=frase.lower().split()

contagem={}

for palavra in palavras:
    contagem[palavra] = contagem.get(palavra,0)+1

print("\nResultado")

for palavra, qtb in contagem.items():
    print(f"{palavra} : {qtb}")

