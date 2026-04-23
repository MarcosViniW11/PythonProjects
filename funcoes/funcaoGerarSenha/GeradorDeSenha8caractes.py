import random
import string

def gerarSenha():
    caracters = string.ascii_letters + string.digits

    #gera senha com 8 caracters aleatorios
    senha = ''.join(random.choice(caracters) for _ in range(8))

    return senha


print(gerarSenha())