import pandas as pd

pd.set_option('display.max_rows',None)
pd.set_option('display.max_columns',None)
pd.set_option('display.width',None)

"""
display.max_rows: quantas linhas o pandas mostra antes de cortar
com .... Com None, não tem limite, mostra todas.
display.max_columns: o mesmo, mas pra colunas. 
None mostra todas, sem esconder as do meio.
display.width: largura em caracteres que o pandas usa pra desenhar a tabela antes de quebrar em várias linhas. 
None deixa o terminal decidir, em vez de forçar uma largura fixa."""

df_recebimento = pd.read_excel(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_originais\recebimento.ods")

print("--"*30)
print("\nPlanilha completa: ")
print(df_recebimento.to_string())

# removendo linha inteira em branco
df_recebimento = df_recebimento.dropna(how="all")
print(df_recebimento.to_string())

# removendo dado ('TOTAL') pelo índece
df_recebimento = df_recebimento.drop(index=[27])
print(df_recebimento.to_string())

# reorganizando índeces após a remoção de dados divergentes e vazios
df_recebimento = df_recebimento.reset_index(drop=True)
print(df_recebimento.to_string())

print("=============================================")
df_recebimento.loc[9, "quantidade recebida"] = 120
print(df_recebimento.loc[9,"quantidade recebida"])
df_recebimento.loc[12, "quantidade recebida"] = 0
print(df_recebimento.loc[12,"quantidade recebida"])
print("=============================================")
print(df_recebimento.to_string())
print(df_recebimento.loc[[9,12]])
df_recebimento = df_recebimento.dropna().reset_index(drop=True)
print(df_recebimento[df_recebimento['quantidade recebida']==0])
df_recebimento = df_recebimento.drop(index=[10])
df_recebimento = df_recebimento.reset_index(drop=True)

df_recebimento["data de recebimento"] = pd.to_datetime(
    df_recebimento["data de recebimento"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
).dt.date

print(df_recebimento[df_recebimento['data de recebimento'].isna()])

df_recebimento['lote'] = df_recebimento['lote'].replace("s/l", 0)

print(df_recebimento.to_string())

df_recebimento["data de recebimento"] = pd.to_datetime(df_recebimento["data de recebimento"])

with pd.ExcelWriter(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_tratados\recebimento_tratado.xlsx", date_format="DD-MM-YYYY",datetime_format="DD-MM-YYYY") as writer:
    df_recebimento.to_excel(writer, index= False)






print("Planilha 'recebimento' tratada e salva com sucesso!")

