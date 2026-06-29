class alunos_academia:
    '''
    cadastra alunos e mostra se estão adimplentes ou inadimplentes
    '''

    def __init__(self, nome, modalidade, em_dia):
        self.nome = nome
        self.modalidade = modalidade
        self.em_dia = em_dia

    def __str__(self):
        if self.em_dia.upper() == 'SIM':
            return f'O aluno {self.nome}, participante da modalidade {self.modalidade}, está em dia com sua mensalidade.'
        else:
            return f'O aluno {self.nome}, participante da modalidade {self.modalidade}, NÃO está em dia com sua mensalidade.'



a1 = alunos_academia('Alessandro', 'Musculação', 'sim')
print(a1)

a2 = alunos_academia('Guilherme', 'Spinning', 'sim')
print(a2)

