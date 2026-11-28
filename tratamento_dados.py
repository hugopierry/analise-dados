import pandas as pd


df_itens = pd.read_excel("itens.xlsx")
df_recebimento = pd.read_excel("recebimento.xlsx")
df_mov = pd.read_excel("movimentacao.xlsx")

print("Itens:")
print(df_itens)
print("Recebimento:")
print(df_recebimento)
print("Movimentação:")
print(df_mov)

print("Unificando planilha itens a planilha de recebimento:")
df_concat = pd.merge(df_itens,df_recebimento, on="codigo")
print(df_concat)

print("Unindo planilha de itens e recebimento à planilha de movimentação: ")
df_concat = pd.merge(df_concat, df_mov, on="codigo")
print(df_concat)

# O que aprendi:

# - Criar variáveis para receber as planilhas utilizando seus respectivos caminhos e visualizar os dados com `print()`.
# - Não é possível utilizar `pd.merge()` para unir três ou mais DataFrames em uma única operação. 
# A função trabalha com dois DataFrames por vez.
# - Para integrar três planilhas, primeiro uno duas delas e, em seguida, 
# utilizo o DataFrame resultante para fazer a integração com a terceira planilha.

duplicados = df_concat.duplicated().sum
print(f"Dados duplicados: {duplicados}")

valores_ausentes = df_concat.isna().sum
print(f"Valores ausentes: {valores_ausentes}")

limpar_duplic = df_concat.drop_duplicates(keep="first")
print(limpar_duplic)

limpar_duplic = df_concat.reset_index(drop=True)






