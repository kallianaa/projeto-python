import contas

class Pessoa:
    def __init__(self, nome: str, idade: int) -> None:
        self.nome = nome
        self.idade = idade

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, nome: str) -> None:
        self._nome = nome

    @property
    def idade(self):
        return self._idade

    @idade.setter
    def idade(self, idade: int) -> None:
        self._idade = idade

    def __repr__(self) -> str:
        class_name = self.__class__.__name__
        attrs = f'{self.nome!r}, {self.idade!r}'
        return f'{class_name}({attrs})'

class Cliente(Pessoa):
    def __init__(self, nome: str, idade: int, cpf: str) -> None:
        super().__init__(nome, idade)
        self.cpf = cpf
        self.conta: contas.Conta | None = None  # Inicializa a conta como None

    @property
    def cpf(self):
        return self._cpf

    @cpf.setter
    def cpf(self, cpf: str) -> None:
        self._cpf = cpf

if __name__ == "__main__":
    cliente1 = Cliente("João", 30, "123.456.789-00")
    print(f"Nome: {cliente1.nome}, Idade: {cliente1.idade}, CPF: {cliente1.cpf}")
    cliente1.conta = contas.ContaCorrente(123, 456, 1000.0, 500.0)
    print(f"Conta do cliente: Agência {cliente1.conta.agencia}, Número {cliente1.conta.numero}, Saldo {cliente1.conta.saldo}, Limite {cliente1.conta.limite}")