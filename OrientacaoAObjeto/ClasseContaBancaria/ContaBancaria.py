

class ContaBancaria:

    def __init__(self,titular,saldo=0):
        self.titular = titular
        self.saldo = saldo

    def exibir(self):
        print(f"{self.titular} {self.saldo}")

    def sacar(self,valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print(f"saque de {valor} saldo Atual: {self.saldo}")
        print("não foi possivel fazer o saque!! SALDO INSUFICIENTE")
    def depositar(self,valor):
        self.saldo += valor
        print(f"deposito de {valor} saldo: {self.saldo}")


