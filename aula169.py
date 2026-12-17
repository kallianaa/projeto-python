# locale para internacionalização de datas e calendários
# https://docs.python.org/3/library/locale.html
# https://learn.microsoft.com/fr-fr/powershell/module/international/get-winsystemlocale?view=windowsserver2022-ps&viewFallbackFrom=win10-ps


import calendar
import locale

# Definindo o locale para o idioma desejado
locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')

print(calendar.calendar(2026))

print(locale.getlocale())  # Exibe o locale atual para datas e horários