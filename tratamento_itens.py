from ast import Return

import pandas as pd

def tratar_itens():
    df_itens = pd.read_excel(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_originais\itens.xlsx")


    print(df_itens)

    valores_duplicado = df_itens.duplicated().sum()
    print(f"\nValores duplicados: {valores_duplicado}")

    valores_duplicado = df_itens[df_itens.duplicated(subset=["codigo"], keep=False)]
    print(f"\nDados duplicados: {valores_duplicado}")

    print("Removendo dados duplicados: ")
    remov_duplic = df_itens.drop_duplicates(subset=["codigo"], keep="first")
    print(remov_duplic)

    print(df_itens.duplicated().sum())

    print("Removendo dados ausentes: ")
    remov_ausentes = df_itens.dropna(how="all")
    print(remov_ausentes)

    print(f"\nDados ausentes: {remov_ausentes}")
    print(df_itens[df_itens.isna().any(axis=1)])
    print(df_itens.dropna())


    print("Dados numéricos:")
    codigo_num = pd.to_numeric(df_itens['codigo'],errors='coerce')
    print(codigo_num)

    print(df_itens[df_itens['codigo'].isna()])
    df = df_itens.dropna(subset=['codigo', 'descricao'], how='all')
    print(df)


    # print(df_itens[df_itens['codigo'].isna()])
    df = df_itens.dropna(subset=["codigo","descricao"], how="all")
    print(df)

    remov = df_itens.dropna(subset=['descricao'], inplace=True)
    print(remov)

    print("resultado")
    print(df_itens.isna().sum())

    print("Planilha completa atualizada")
    print(df_itens.to_string())

    print("Removendo dados inconsistentes:")
    df_itens.drop(index=[17,37], inplace= True)
    print(df_itens.to_string())

    print("Análise gerarl")
    print(df_itens.info())

    print("Reorganizando índices")
    df_itens.reset_index(drop=True, inplace=True)
    print(df_itens)

    return df_itens
    