import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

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


# Investigação 5 — Correlação entre variáveis

colunas_numericas = df.select_dtypes(include="number")
colunas_numericas = colunas_numericas.drop(columns=["codigo"])
correlacao =  colunas_numericas.corr()
print("\nMatriz de correlação:")
print(correlacao)

#- select_dtypes() seleciona as colunas numéricas.
# - .corr() calcula a correlação entre essas colunas.
# - A matriz permite investigar se duas variáveis apresentam comportamentos relacionados.

# Investigação 6 — Distribuição dos dados

distribuicao = df[["descricao","variacao por periodo"]]
print(distribuicao) 

# Etapa A — Ordenar os produtos
distribuicao = distribuicao.sort_values(
    by="variacao por periodo",
    ascending=False
)
# O argumento ascending=False organiza do maior para o menor.
print(distribuicao)

# Etapa B — Calcular estatísticas
print(distribuicao["variacao por periodo"].describe())

# Etapa C — Criar um histograma

# plt.hist(
#     df["variacao por periodo"],
#     bins=10
# )

# plt.title("Distribuição da variação por produto")
# plt.xlabel("Variação por período")
# plt.ylabel("Quantidade de produtos")

# plt.show()

# Investigação 7 — Comparação entre média e mediana

"""- Qual é a média da variação?
- Qual é a mediana?
- Existe uma diferença expressiva entre elas?"""

print("Qual é a média da variação?")
media = df["variacao por periodo"].mean()
mediana = df["variacao por periodo"].median()

print("Média de variação?")
print(f"Média da variação por período: {media:.2f} unidades.")
print(f"Mediana: {mediana:.2f} unidades.")

print("\n\nTop 10 itens com maiores variações:")
maiores_variacoes = df.nlargest(10, "variacao por periodo")

print(maiores_variacoes[["codigo", "descricao", "variacao por periodo"]])

print("# Média sem o maior valor de variação")
df_sem_maior = df[df["variacao por periodo"]!= df["variacao por periodo"].max()]

media_sem_maior = df_sem_maior["variacao por periodo"].mean()
print(f"Média original:{media:.2f}")
print(f"Média sem o maior valor: {media_sem_maior:.2f}")


print(df["variacao por periodo"].describe())


