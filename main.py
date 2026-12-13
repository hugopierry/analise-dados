"""
Módulo principal (main), responsável por orquestrar o fluxo de execução do projeto.
Coordena a chamada dos módulos de tratamento das planilhas de itens, recebimento e movimentação, 
gerando os respectivos arquivos tratados.
Posteriormente, realiza a integração das três bases de dados por meio do método `pd.merge()`, 
consolidando as informações em uma única planilha.
"""

import pandas as pd



itens = pd.read_excel(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_tratados\itens_tratados.ods")
rcb = pd.read_excel(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_tratados\recebimento_tratado.xlsx")
mov = pd.read_excel(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_tratados\movimentacao_tratada.ods")

print("Itens:")
print(itens)
print()
print(itens.shape)
print(itens.head())

print("\n\nRecebimento:")
print(rcb)
print()
print(rcb.shape)
print(rcb.head())

print("\n\nMovimentação:")
print(mov)
print()
print(mov.shape)
print(mov.head())

# Início de tratamento: 
# planilha 'itens'
df_itens = itens.drop_duplicates(subset="codigo")
print(df_itens.shape)

df_rcb = rcb.copy()
df_rcb["quantidade recebida"] =  df_rcb["quantidade recebida"].astype(str).str.replace(" un","").astype(int)
print(df_rcb)

# agruapando e somando os saldos recebidos registradas na planilha 'recebimento'
df_rcb_s = df_rcb.groupby(["codigo", "descricao"], as_index=False)["quantidade recebida"].sum()
print(df_rcb_s)

# print(df_rcb_s[df_rcb_s["codigo"] == 7896001])
