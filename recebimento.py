import pandas as pd

df_arquivo_recebimento = pd.read_excel(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_originais\recebimento.ods")
print(df_arquivo_recebimento)


print("# buscando dados específicos duplicados")
dados_duplicados = df_arquivo_recebimento[df_arquivo_recebimento.duplicated(keep=False)]
print(dados_duplicados)

print("Removendo dados duplicados")
remov_duplicados = df_arquivo_recebimento.drop_duplicates(keep="first")
print(remov_duplicados)

# remove apenas dados duplicados, mas mantendo o dado original único

print("\nLocalizando dados em branco 'NaN':")
dados_ausentes = df_arquivo_recebimento[df_arquivo_recebimento.isna().any(axis=1)]
print(dados_ausentes)

print("\nEliminando dados incompletos: ")
remov_inuteis = df_arquivo_recebimento.dropna(subset=["codigo","descricao","quantidade recebida","data de recebimento","lote"])
print(remov_inuteis)


df_arquivo_recebimento = df_arquivo_recebimento[df_arquivo_recebimento['quantidade recebida']!= -120]
print(df_arquivo_recebimento)
# remove o dado específico '-120'

df_arquivo_recebimento = df_arquivo_recebimento[df_arquivo_recebimento['codigo'] != 'TOTAL']

# remove linhas em branco
df_arquivo_recebimento = df_arquivo_recebimento.dropna(how="all")
print(df_arquivo_recebimento)

# padronizar dado específico
df_arquivo_recebimento['quantidade recebida']= (df_arquivo_recebimento['quantidade recebida'].astype(str).str.replace('un',' ', regex=False).str.strip())

df_arquivo_recebimento['quantidade recebida'] = pd.to_numeric(df_arquivo_recebimento['quantidade recebida'],errors='coerce')


# Explicação:
# 46332: número serial do Excel.
# 10/10/2026: data em texto.
# 2026-10-24: data em texto no padrão ISO.
df_arquivo_recebimento["data de recebimento"] = pd.to_datetime(
    df_arquivo_recebimento['data de recebimento'],
    errors='coerce'
)

# Explicação:
# format='mixed': permite interpretar diferentes formatos de data.
# dayfirst=True: considera o dia antes do mês nas datas ambíguas.
# errors='coerce': transforma datas inválidas em NaT.
print(df_arquivo_recebimento["data de recebimento"])

print("Verificando se ainda há alguma data inválida: ")
print(df_arquivo_recebimento["data de recebimento"].isna().sum())

print(df_arquivo_recebimento[df_arquivo_recebimento['data de recebimento'].isna()])

df_arquivo_recebimento = df_arquivo_recebimento[df_arquivo_recebimento['codigo']!= 7890000]



print(df_arquivo_recebimento.shape)
print(df_arquivo_recebimento.head())

print(df_arquivo_recebimento["data de recebimento"].dtype)

df_arquivo_recebimento["data de recebimento"] = (
    df_arquivo_recebimento["data de recebimento"].dt.strftime("%d/%m/%Y")
)
df_arquivo_recebimento.to_excel(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_tratados\recebimento_tratado.ods",index= False,engine="odf")
print("Planilha 'recebimento' tratada e salva com sucesso!")
