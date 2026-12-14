import pandas as pd
from pathlib import Path

# caminho da base integrada
caminho = Path("dados_tratados/dados_tratados.ods")

# leitura da planilha
df = pd.read_excel(caminho, engine="odf")

print(df)

# Investigação 1 — Dimensão da base
print(df.shape)

# Investigação 2 — Visualizar os registros
print(df.head())

# Investigação 3 — Estrutura e tipos de dados
print(df.info())

# Investigação 4 — Estatísticas descritivas
print(df.describe())


print("Itens com quanitade recebida maior que 1000 unidades: ")
print(df[df["quantidade recebida"]> 1000])

print("------------------------------------------------------------")
alerta = df[df["variacao por periodo"] < 0]
# print("Verificar o saldo disponível do item:")
# print(alerta)

# print("Itens sem movimentação: ")
sem_mov = df[df["quantidade movimentada (saida)"] == 0]
# print(sem_mov)

# print("Padronização de textos:\n ")
# df["descricao"].str.upper()
# print(df)

df["descricao"] = df["descricao"].str.upper()
print(df)
print()
print("------------------------------------------------------------")
print("\nEstatísticas de dados analisados: ".center(50))
print()
print("\nItens com saldo negativo: ")
alerta = df[df["variacao por periodo"] < 0]
print(alerta)

print("\nQuantitade recebida maior que 1000 unidades: ")
maior_1000 =df[df["quantidade recebida"]> 1000]
print(maior_1000)

print("\nSem movimentação: ")
sem_mov = df[df["quantidade movimentada (saida)"] == 0]
print(sem_mov)

print()
print("itens duplicados: ")
duplicados = df[df["codigo"].duplicated()]
print(duplicados)

print("Total recebido e total de saída: ")
total_recebido = df[["quantidade recebida", "quantidade movimentada (saida)"]].sum()
print(total_recebido)

with pd.ExcelWriter("analises.ods") as writer:
    alerta.to_excel(writer, sheet_name="Saldo negativo", index=False)
    sem_mov.to_excel(writer, sheet_name="Sem movimentacao", index=False)
    duplicados.to_excel(writer, sheet_name="Duplicados", index=False)
    maior_1000.to_excel(writer, sheet_name="Item maior que 1000 unidades", index=False)







