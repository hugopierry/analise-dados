import pandas as pd

df_arquivo_movimentacao = pd.read_excel(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_originais\movimentacao.xlsx")
print(df_arquivo_movimentacao)

print("# tipos de dados")
print(df_arquivo_movimentacao.info())

print("# verificar duplicidade")
print(df_arquivo_movimentacao.duplicated().sum())

print("# localizando dado duplicado")
print(df_arquivo_movimentacao.duplicated().sum())


print("\nRemovendo dupliciade: ")
df_arquivo_movimentacao = df_arquivo_movimentacao.drop_duplicates()
print(df_arquivo_movimentacao)


print("# verificar duplicidade")
print(df_arquivo_movimentacao.duplicated().sum())

print("Planilha atual:\n")
print(df_arquivo_movimentacao)

df_arquivo_movimentacao = df_arquivo_movimentacao.dropna()
print(df_arquivo_movimentacao)

df_arquivo_movimentacao = df_arquivo_movimentacao.drop(index=22)
print(df_arquivo_movimentacao)

df_arquivo_movimentacao = df_arquivo_movimentacao[df_arquivo_movimentacao['saldo']!= -85]
print(df_arquivo_movimentacao)



# padronizar dado específico
df_arquivo_movimentacao['quantidade movimentada (saida)']= (df_arquivo_movimentacao['quantidade movimentada (saida)'].astype(str).str.replace('un',' ', regex=False).str.strip())
print(df_arquivo_movimentacao)

df_arquivo_movimentacao = df_arquivo_movimentacao.drop(index=36)
print("="*60)
print("Planilha tratada")
print(df_arquivo_movimentacao)

print("Revisão")
print(df_arquivo_movimentacao.shape)
print(df_arquivo_movimentacao.info())
print(df_arquivo_movimentacao.isnull().sum())
print(df_arquivo_movimentacao.duplicated().sum())


df_arquivo_movimentacao.to_excel(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_tratados\movimentacao_tratado.ods",index= False,engine="odf")
print("Planilha 'movimentação' tratada e salva com sucesso!")
