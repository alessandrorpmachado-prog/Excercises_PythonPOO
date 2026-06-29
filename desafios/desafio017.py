from rich import print
from rich.panel import Panel

class Produto:
    def __init__(self, produto, preco):
        self.produto = produto
        self.preco = preco


   # def __str__(self):
      #  return f'{self.produto} {self.preco}'

    def etiqueta(self):
        conteudo = f"{self.produto.center(30, ' ')}" #escreve o nome, centraliza entre 30 caracteres, e na esquerda e direita e ecoloca o sinal -, ou qualquer coisa que quier, inclusive um espaco vazio
        #atencao com aspas duplas e aspas simples!!!!
        conteudo += f"{'-' * 30}"
        #abaixo, eu coloco o preco formatado.
        precof = f"R${self.preco:,.2f}"
        conteudo += f"{precof.center(30, '.')}"
        etiqueta = Panel(conteudo, title= 'Ítem', width=34) #34, pois o painel tem a linha (1 caracter) e um espaco entre a linha e i inicio de "conteudo", entao fica 30 de conteudo, mais 2 de cada lado
        print(etiqueta)


p1 = Produto('Iphone 17 Turbo', 17_500.00)
p1.etiqueta() #aqui eu chamo a etiqueta. Não coloco o print, pois lá em cima, na função, já há o print. Se eu usar o return lá em cima, aí sim precisaria do print
#cria o produto (acima) e depois manda imprimir a etiqueta do produto(abaixo)
p2 = Produto('Notebook Gamer', 38_000.00)
p2.etiqueta()