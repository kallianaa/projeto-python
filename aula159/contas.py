import abc

class Conta(abc.ABC):
    def __init__(self, agencia: int, numero: int, saldo: float = 0):
        self._agencia = agencia
        self._numero = numero
        self._saldo = saldo

    @property
    def agencia(self):
        return self._agencia

    @property
    def numero(self):
        return self._numero

    @property
    def saldo(self):
        return self._saldo

    @abc.abstractmethod
    def sacar(self, valor: float) -> float:
        pass

    def depositar(self, valor: float) -> float:
        if valor > 0:
            self._saldo += valor
            print(f'Depósito de R${valor:.2f} realizado com sucesso.')
        else:
            print('Valor de depósito inválido.')
        return self._saldo

    def detalhes(self, msg: str = '') -> None:
        print(f'Agência: {self._agencia} | Número: {self._numero} | Saldo: R${self._saldo:.2f} {msg}')
        print("----------------------------------------")

    def __repr__(self):
        class_name = self.__class__.__name__
        attrs = f'{self.agencia!r}, {self.numero!r}, {self.saldo!r}'
        return super().__repr__()

class ContaPoupanca(Conta):
    def sacar(self, valor):
        if valor <= 0:
            print('Valor de saque inválido.')
            return False
        if valor > self._saldo:
            print('Saldo insuficiente para saque.')
            return False
        self._saldo -= valor
        print(f'Saque de R${valor:.2f} realizado com sucesso.')
        return True
        self.detalhes(f'| Saque: R${valor:.2f}')

class ContaCorrente(Conta):
    def __init__(self, agencia: int, numero: int, saldo: float, limite):
        super().__init__(agencia, numero, saldo)
        self._limite = limite

    @property
    def limite(self):
        return self._limite

    def sacar(self, valor):
        if valor <= 0:
            print('Valor de saque inválido.')
            return False
        if valor > (self._saldo + self._limite):
            print('Saldo insuficiente para saque.')
            return False
        self._saldo -= valor
        print(f'Saque de R${valor:.2f} realizado com sucesso.')
        return True
    
    def __repr__(self):
            class_name = self.__class__.__name__
            attrs = f'{self.agencia!r}, {self.numero!r}, {self.saldo!r}, {self.limite!r}'
            return f'{class_name}({attrs})'