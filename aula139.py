# Exercício com classes
# 1 - Crie uma classe Carro (Nome)
# 2 - Crie uma classe Motor (Nome)
# 3 - Crie uma classe Fabricante (Nome)
# 4 - Faça a ligação entre Carro tem um Motor
# Obs.: Um motor pode ser de vários carros
# 5 - Faça a ligação entre Carro e um Fabricante
# Obs.: Um fabricante pode fabricar vários carros
# Exiba o nome do carro, motor e fabricante na tela

class Carro:
    def __init__(self, nome):
        self.nome = nome
        self._motor = None
        self._fabricante = None

    @property
    def motor(self):
        return self._motor

    @motor.setter
    def motor(self, motor):
        self._motor = motor

    @property
    def fabricante(self):
        return self._fabricante

    @fabricante.setter
    def fabricante(self, fabricante):
        self._fabricante = fabricante

    def exibir_informacoes(self):
        print(f'Carro: {self.nome}')
        print(f'Motor: {self.motor.nome}')
        print(f'Fabricante: {self.fabricante.nome}')
        print()

class Motor:
    def __init__(self, nome):
        self.nome = nome

    def exibir_informacoes(self):
        print(f'Motor: {self.nome}')
        print()

class Fabricante:
    def __init__(self, nome):
        self.nome = nome

    def exibir_informacoes(self):
        print(f'Fabricante: {self.nome}')
        print()

# Criando instâncias de Motor e Fabricante
motor1 = Motor('Motor V8')
fabricante1 = Fabricante('Ford')

# Criando instância de Carro
carro1 = Carro('Fiesta')
carro1.motor = motor1
carro1.fabricante = fabricante1
carro1.exibir_informacoes()

carro2 = Carro('Mustang')
carro2.motor = motor1
carro2.fabricante = fabricante1
carro2.exibir_informacoes()