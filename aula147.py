# Criando Exceptions em Python Orientado a Objetos
# Para criar uma Exception em Python, você só precisa herdar de alguma exceção da linguagem.
# A recomendação da doc é herdar de Exception.
# https://docs.python.org/3/library/exceptions.html
# Criando exceções (comum colocar Error ao final)
# Levantando (raise) / Lançando (throw) exceções
# Relançando exceções
# Adicionando notas em exceções (3.11.0)




class MeuErro(Exception):
    pass

class OutroError(Exception):
    pass

def levantar():
    exception_ = MeuErro('Mensagem de erro')
    raise exception_

try:
    levantar()
except (MeuErro, ZeroDivisionError) as error:
    print(error.__class__.__name__)
    print(error.args)  # ('Mensagem de erro',)
    print()
    exception_ = MeuErro('Mensagem de erro')
    raise  # relançando a exceção