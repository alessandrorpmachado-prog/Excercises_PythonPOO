#Aula 4
#declaracao de classes
class Gafanhoto:
    def __init__(self): # metodo construtor
        #dentro do método construtos eu declaro meus atributos de intancia
        #os atributos sao as caracteristicas do objeto
        self.nome = ''
        self.idade = 0

        #metodos de instancia
        #metodos sao as acoes ou comportamentos que o objeto pode usar
    def aniversario(self):
        self.idade = self.idade + 1

    def mensagem(self):
        return f'{self.nome} é Gafanhoto e tem {self.idade} anos de idade.'



#declaracao de objetos
# a CLASSE (forma) Gafanhoto criou vávior OBJETOS (g1, g2...)
g1 = Gafanhoto() # eu criei um ojeto (g1) que é da classe Gafanhoto
# por g1 ser da classe gafanhoto, ele tem os ATRIBUTOS nome e idade e tem os MÉTODOS aniversário e idade
g1.nome = 'Maria'
g1.idade = 47 #atributos nao têm parênteses
g1.aniversario() #métodos têm parênteses
print(g1.mensagem())

#o self é quem chama a funcao, g1, g2, por exemplo.

g2 = Gafanhoto()
g2.nome = 'Mauro'
g2.idade = 20
print(g2.mensagem())
