from rich import print
from rich.panel import Panel


class churrasco:
    #atributos de classe:
    consumo_padrao = 0.400 #casa pessoa consome 400g de carne
    preco_kg = 89.90 #preco do kg da carne

    def __init__(self, titulo, quantidade):
        #atributos de instância
        self.titulo = titulo
        self.quantidade = quantidade

    def __str__(self):
        return f'Esse é o {self.titulo}, com {self.quantidade} pessoas participando.'

    def analise_churrasco(self):


        analise_churrasco = Panel(conteudo, title = Churrasco, width=40)
        print(etiqueta)





c1 = churrasco('Churrasco dos Amigos', 15)
c1.analise_churrasco()

#Consumo padrão: 400g por pessoa
#Preço da carne: R$89,00/Kg


