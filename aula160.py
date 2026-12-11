# dataclasses - O que são dataclasses?
# O módulo dataclasses fornece um decorador e funções para criar métodos como
# __init__(), __repr__(), __eq__() (entre outros) em classes definidas pelo usuário.
# Em resumo: dataclasses são syntax sugar para criar classes normais.
# Foi descrito na PEP 557 e adicionado na versão 3.7 do Python.
# doc: https://docs.python.org/3/library/dataclasses.html


from dataclasses import dataclass, asdict, astuple, field


@dataclass
class Pessoa:
    nome: str
    sobrenome: str
    idade: int = 0
    enderecos: list[str] = field(default_factory=list)

    # def __post_init__(self):
    #     self.nome_completo = f'{self.nome} {self.sobrenome}'

    # @property
    # def nome_completo(self):
    #     return f'{self.nome} {self.sobrenome}'

    # @nome_completo.setter
    # def nome_completo(self, valor):
    #     nome, *sobrenome = valor.split()
    #     self.nome = nome
    #     self.sobrenome = ' '.join(sobrenome)

if __name__ == '__main__':
    # pessoa1 = Pessoa('Kalli', 'Silva', 31)
    # pessoa2 = Pessoa('Kalli', 'Silva', 31)
    # print(pessoa1 == pessoa2)  # True
    # print(pessoa1.nome_completo)  # Pessoa(nome='Kalli', sobrenome='Silva', idade=31)
    pessoa1 = Pessoa('Kalli', 'Silva')
    lista = [Pessoa('A', 'Z'), Pessoa('A', 'B'), Pessoa('A', 'C')]
    ordenada = sorted(lista, reverse=False, key=lambda pessoa: pessoa.sobrenome)
    print(ordenada)
    print(asdict(pessoa1).keys())
    print(asdict(pessoa1).values())
    print(asdict(pessoa1).items())
    print(astuple(pessoa1)[0])
