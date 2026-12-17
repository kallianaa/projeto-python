# os.listdir para navegar em diretórios
# Doc: https://docs.python.org/3/library/os.html#os.listdir

# C:\Users\egla1055\CURSO-PYTHON

import os

caminho = os.path.join('/User', 'egla1055', 'Desktop', 'CURSO-PYTHON')

for item in os.listdir(caminho):
    caminho_completo = os.path.join(caminho, item)
    if os.path.isdir(caminho_completo):
        print(f'Diretório: {item}')
    else:
        print(f'Arquivo: {item}')