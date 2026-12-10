import abc

class Conta(abc.ABC):
    def __init__(self, agencia, numero, saldo):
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
    def sacar(self, valor):
        pass

    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print(f'Depósito de R${valor:.2f} realizado com sucesso.')
        else:
            print('Valor de depósito inválido.')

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

class ContaCorrente(Conta):
    def __init__(self, agencia, numero, saldo, limite):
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
