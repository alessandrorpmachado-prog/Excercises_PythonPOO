#Aula 4
#declaracao de classes
class Gafanhoto:
    '''
    Classe: Gafanhoto
    Atribuição de nome e idade
    '''
    def __init__(self, nome = '', idade = 0): # como padrao, nome é vazio e idade é zero. se nao colocar nada fica assim: vazio e zero
        #dentro do método construtos eu declaro meus atributos de intancia
        #os atributos sao as caracteristicas do objeto
        self.nome = nome
        self.idade = idade

        #metodos de instancia
        #metodos sao as acoes ou comportamentos que o objeto pode usar
    def aniversario(self):
        self.idade = self.idade + 1

    def __str__(self): #Dunder Method # substitui a linha 'mensagem'e simplifica o codigo
        return f'{self.nome} é gafanhoto e tem {self.idade} anos de idade.'

    def __getstate__(self):
        return f'Estado: nome = {self.nome}; idade = {self.idade}.'

    #def mensagem(self):
    #    return f'{self.nome} é Gafanhoto e tem {self.idade} anos de idade.'



#declaracao de objetos
# a CLASSE (forma) Gafanhoto criou vávior OBJETOS (g1, g2...)
g1 = Gafanhoto('Maria', 17) # eu criei um ojeto (g1) que é da classe Gafanhoto
# por g1 ser da classe gafanhoto, ele tem os ATRIBUTOS nome e idade e tem os MÉTODOS aniversário e idade
g1.aniversario() #métodos têm parênteses
g1.aniversario()
print(g1)
print(g1.__dict__) #Atribute # mostra em forma de dicionário
print(g1.__getstate__())
print(g1.__class__)
print(g1.__doc__) # help do programa (dados inseridos logo depois da inserção da classe. Linha 3)