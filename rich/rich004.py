from rich import print
from rich import inspect


class ContaBancaria:
    '''
    Cria uma conta bancária que permita depósitos e saques
    '''
    def __init__(self, id, nome, saldo = 0):
        self.id = id
        self.titular = nome
        self.saldo = saldo

    def __str__(self):
        return f'A conta {self.id}, do titular {self.titular}, possui um valor investido total de R${self.saldo:,.2f}.'

    def deposito(self, valor):
        self.saldo += valor
        print(f'Depósito de {valor} autorizado na conta de {self.titular}. Saldo atualizado: R${self.saldo}.')

    def saque(self, valor):
        if valor > self.saldo:
            print(f'Saque de valor de R${valor} NEGADO na conta {self.id}')
        else:
            self.saldo -= valor
            print(f'Saque de {valor} autorizado na conta de {self.titular}. Saldo atualizado: R${self.saldo}')

c = ContaBancaria(58675-7, 'Alessandro', 11700000)
inspect(c)