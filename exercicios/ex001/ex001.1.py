class Cliente:
    def __init__(self):
        self.nome = ''
        self.idade = 0
        self.patrimonio = 0
        self.renda = 0

    def mensagem(self):
        return f'{self.nome} possui {self.idade} anos de idade. Sua renda é de R${self.renda} e seu patrimônio é de R${self.patrimonio}.'


cliente1 = Cliente()
cliente1.nome = 'Marcos'
cliente1.idade = 34
cliente1.patrimonio = 1200000
cliente1.renda = 35000
print(cliente1.mensagem())

cliente2 = Cliente()
cliente2.nome = 'Alessandro'
cliente2.idade = 43
cliente2.patrimonio = 11700000
cliente2.renda = 52000
print(cliente2.mensagem())

