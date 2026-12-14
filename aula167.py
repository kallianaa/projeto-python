# Exercício solucionado: calculando as datas e parcelas de um empréstimo
# Maria pegou um empréstimo de 1.000.000 para realizar o pagamento em 5 anos.
# A data em que ela pegou o empréstimo foi 20/12/2020 e o vencimento de cada parcela é no dia 20 de cada mês.
# - Crie a data do empréstimo
# - Crie a data do final do empréstimo
# - Mostre todas as datas de vencimento e o valor de cada parcela

from datetime import datetime, timedelta

emprestimo = 1000000
data_emprestimo = datetime(2020, 12, 20)
data_final = data_emprestimo + timedelta(days=5*365)

print(f"Data do empréstimo: {data_emprestimo.strftime('%d/%m/%Y')}")
print(f"Data do final do empréstimo: {data_final.strftime('%d/%m/%Y')}")

parcelas = []
for i in range(60):  # 5 anos * 12 meses
    data_vencimento = data_emprestimo + timedelta(days=i*30)
    valor_parcela = emprestimo / 60
    parcelas.append((data_vencimento, valor_parcela))

for data, valor in parcelas:
    print(f"Data de vencimento: {data.strftime('%d/%m/%Y')}, Valor da parcela: R$ {valor:,.2f}")

