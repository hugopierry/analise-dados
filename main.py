"""
Módulo principal (main), responsável por orquestrar o fluxo de execução do projeto.
Coordena a chamada dos módulos de tratamento das planilhas de itens, recebimento e movimentação, 
gerando os respectivos arquivos tratados.
Posteriormente, realiza a integração das três bases de dados por meio do método `pd.merge()`, 
consolidando as informações em uma única planilha.
"""

import pandas as pd

# importação de planilhas:
# itens, recebimento e movimentação.
itens = pd.read_excel(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_tratados\itens_tratados.ods")
rcb = pd.read_excel(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_tratados\recebimento_tratado.xlsx")
mov = pd.read_excel(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_tratados\movimentacao_tratada.ods")

# resumo de planilhas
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

# ajuste de dado específico
df_rcb = rcb.copy()
df_rcb["quantidade recebida"] =  df_rcb["quantidade recebida"].astype(str).str.replace(" un","").astype(int)
print(df_rcb)

# agruapando e somando os saldos recebidos registradas na planilha 'recebimento'
df_rcb_s = df_rcb.groupby(["codigo", "descricao"], as_index=False)["quantidade recebida"].sum()
print(df_rcb_s)

# removendo dado incorreto
df_rcb_s = df_rcb_s[df_rcb_s["descricao"] !="ITEM NAO CADASTRADO"]

# soma os recebimentos por código (NOVO)
df_rcb_s = df_rcb_s.groupby("codigo",as_index=False)["quantidade recebida"].sum()
print(df_rcb_s)
# nesse código, é agrupado os valores repetidos do mesmo código

# aplicando o MERGE 
print("\n\nUnindo planilha:")

unificacao_planilha = pd.merge(df_itens, df_rcb_s[["codigo" , "quantidade recebida"]], on="codigo",how="outer")
print(unificacao_planilha)

# localiza e exibi linhas em branco
print(unificacao_planilha[unificacao_planilha.isna().any(axis=1)])

unificacao_planilha = unificacao_planilha[unificacao_planilha["quantidade recebida"].notna()]

# preenche a célula vazia com 'Verificar descrição correta'
unificacao_planilha["descricao"] = unificacao_planilha["descricao"].fillna("Verificar descrição correta")

print(unificacao_planilha)


print("\n\nPlanilha final:")
# unindo a planilha unificada com a de movimentação
unificacao_planilha = pd.merge(unificacao_planilha,mov[["codigo", "quantidade movimentada (saida)"]],on="codigo",how="left")

# trocar valores vazios por 0
unificacao_planilha["quantidade movimentada (saida)"] =unificacao_planilha[  "quantidade movimentada (saida)"].fillna(0)

# calcular o saldo
unificacao_planilha["variacao por periodo"] = unificacao_planilha["quantidade recebida"] - unificacao_planilha["quantidade movimentada (saida)"]


print(unificacao_planilha)

dados_tratados = unificacao_planilha.to_excel(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_tratados\relatorio_entradas_saidas.ods", index= False)

print("Planilhas tratadas com sucesso!")


