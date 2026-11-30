# Relações entre classes: associação, agregação e composição

# Composição é uma especialização da agregação.
# Mas nela, quando o objeto "pai" for apagado, todas as referências dos objetos filhos também são apagadas.

class Cliente:
    def __init__(self, nome):
        self.nome = nome
        self.endereco = []

    class Endereco:
        def __init__(self, rua, numero, cidade):
            self.rua = rua
            self.numero = numero
            self.cidade = cidade

    def inserir_endereco(self, rua, numero, cidade):
        self.endereco.append(self.Endereco(rua, numero, cidade))

    def listar_enderecos(self):
        for endereco in self.endereco:
            print(f'Rua: {endereco.rua}, Número: {endereco.numero}, Cidade: {endereco.cidade}')

    def inserir_endereco_externo(self, endereco):
        self.endereco.append(endereco)

    def __del__(self):
        print(f'Cliente {self.nome} foi removido.')
        for endereco in self.endereco:
            del endereco

class Endereco:
    def __init__(self, rua, numero, cidade):
        self.rua = rua
        self.numero = numero
        self.cidade = cidade

    def __del__(self):
        print(f'Endereço {self.rua}, {self.numero}, {self.cidade} foi removido.')

cliente1 = Cliente('Nala')
cliente1.inserir_endereco('Rua A', 123, 'Cidade X')
cliente1.inserir_endereco('Rua B', 456, 'Cidade Y')
print(f'Endereços do cliente {cliente1.nome}:' )
cliente1.listar_enderecos()
endereco_externo = Endereco('Rua C', 789, 'Cidade Z')
cliente1.inserir_endereco_externo(endereco_externo)

del cliente1
