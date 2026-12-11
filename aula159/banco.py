import pessoas
import contas



class Banco():
    def __init__(self, agencias: list [int] | None= None, clientes: list [pessoas.Pessoa] | None= None, contas: list [contas.Conta] | None= None):
        self.agencias = agencias or []
        self.clientes = clientes or []
        self.contas = contas or []

    def _checa_agencia(self, conta):
        if conta.agencia in self.agencias:
            return True
        return False

    def _checa_cliente(self, cliente):
            if cliente.conta.agencia in self.clientes:
                return True
            return False
    
    def _checa_conta(self, conta):
        if conta.agencia in self.contas:
            return True
        return False

    def _checa_cliente_conta(self, cliente, conta):
        if cliente.conta == conta:
            return True
        return False

    def autenticar(self, cliente: pessoas.Pessoa, conta: contas.Conta):
        if cliente not in self.clientes:
            print("Cliente não encontrado.")
            return False
        if conta not in self.contas:
            print("Conta não encontrada.")
            return False
        if conta.agencia not in self.agencias:
            print("Agência não autorizada.")
            return False
        if not self._checa_cliente_conta(cliente, conta):
            print("Conta não pertence ao cliente.")
            return False
        return True

    def __repr__(self):
        class_name = self.__class__.__name__
        attrs = f'{self.agencias!r}, {self.clientes!r}, {self.contas!r}'
        return f'{class_name}({attrs})'

if __name__ == "__main__":
    banco = Banco(agencias=[123, 456], clientes=[], contas=[])
    cliente1 = pessoas.Cliente("João", 30, "123.456.789-00")
    cliente1.conta = contas.ContaCorrente(123, 456, 1000.0, 500.0)
    banco.clientes.append(cliente1)
    banco.contas.append(cliente1.conta)

    print(banco)

    # Testando autenticação
    if banco.autenticar(cliente1, cliente1.conta):
        print("Autenticação bem-sucedida.")
    else:
        print("Falha na autenticação.")