import secrets
import string
# padrao com caracters de segurança
def gerarSenha(tamanho=12):

    caracters = string.ascii_letters + string.digits + string.punctuation

    senha = "".join(secrets.choice(caracters) for i in range(tamanho))
    return senha


print(gerarSenha(16))
