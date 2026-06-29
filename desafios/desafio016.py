from rich import inspect
from rich import print

class Funcionario:
    #atributos de classe (vai para toda a clase, c1, c2, c3, etc.)
    empresa = 'Curso em Vídeo'

    def __init__(self, nome, setor, cargo):
        #atributos de instância (c1 é um objeto com seus próprios atributos que sao individuais)
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentacao(self):
        return f':handshake: Olá, sou {self.nome} e sou {self.cargo} no setor de {self.setor} da empresa {Funcionario.empresa}'


c1 = Funcionario('João', 'Administração', 'Diretor')
print(c1.apresentacao())
#inspect(c1, methods=True)

c2 = Funcionario('Ana', 'Compras', 'Gerente')
print(c2.apresentacao())

c3 = Funcionario('Guilherme', 'Diretoria', 'Diretor Chefe')
print(c3.apresentacao())