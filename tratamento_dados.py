import pandas as pd


df_itens = pd.read_excel("itens.xlsx")
df_recebimento = pd.read_excel("recebimento.xlsx")
df_mov = pd.read_excel("movimentacao.xlsx")

# O que aprendi:

# - Criar variáveis para receber as planilhas utilizando seus respectivos caminhos e visualizar os dados com `print()`.
# - Não é possível utilizar `pd.merge()` para unir três ou mais DataFrames em uma única operação. 
# A função trabalha com dois DataFrames por vez.
# - Para integrar três planilhas, primeiro uno duas delas e, em seguida, 
# utilizo o DataFrame resultante para fazer a integração com a terceira planilha.








