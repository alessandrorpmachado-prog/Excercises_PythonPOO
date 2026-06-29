from rich import print

class Pessoal:
    empresa = 'Pádua Machado Corporation'
    ano = 2027

    def __init__(self, nome, cargo, salario):
        self.nome = nome
        self.cargo = cargo
        self.salario = salario

    def texto(self):
        return f':handshake: Olá, meu nome é [blue]{self.nome}, no ano de {Pessoal.ano} eu trabalho na {Pessoal.empresa} no cargo de {self.cargo} e meu salário é de R${self.salario:,.2f}.'



a1 = Pessoal('Alessandro', 'CEO', 150_000.00)
print(a1.texto())

a2 = Pessoal('Arthur', 'Diretor de TI', 75_000.00)
print(a2.texto())

a3 = Pessoal('Eduardo', 'Gerente de TI', 55_000.00)
print(a3.texto())