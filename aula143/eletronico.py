from log import LogFileMixin, LogPrintMixin

class Eletronico:
    def __init__(self, nome):
        self._nome = nome
        self._ligado = False

    def ligar(self):
        if not self._ligado:
            self._ligado = True
        print(f"{self._nome} está ligado.")

    def desligar(self):
        if self._ligado:
            self._ligado = False
        print(f"{self._nome} está desligado.")



class Smartphone(Eletronico, LogFileMixin, LogPrintMixin):
    def ligar(self):
        super().ligar()

        if self._ligado:
            self.log_success(f"{self._nome} foi ligado com sucesso.")

    def desligar(self):
        super().desligar()

        if not self._ligado:
            self.log_error(f"{self._nome} foi desligado com sucesso.")
