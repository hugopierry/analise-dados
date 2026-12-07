
import pandas as pd

def tratar_movimentacao():
    coluna_saida = "quantidade movimentada (saida)"

    # 1. Leitura
    df_mov = pd.read_excel(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_originais\movimentacao.xlsx",
    dtype={"codigo": str},)

    print("lido:", df_mov.shape)

    # 2. Remove linhas sem código
    df_mov = df_mov.dropna(subset=["codigo"])
    print("sem vazio:", df_mov.shape)

    # 3. Padroniza texto
    df_mov["codigo"] = df_mov["codigo"].str.strip()
    df_mov["descricao"] = df_mov["descricao"].str.strip().str.upper()

    # 4. Converte a quantidade de texto para número
    df_mov[coluna_saida] = pd.to_numeric(
        df_mov[coluna_saida].astype(str).str.replace("un", "",regex=False).str.strip(),
        errors="coerce",

    )
    print("padronizado:", df_mov.shape)

    # 5. Mantém só códigos numéricos
    df_mov = df_mov[df_mov['codigo'].str.isdigit()]
    print("só códigos numéricos:", df_mov.shape)

    # 6. Remove duplicatas, ficando com a linha de maior saída
    df_mov = df_mov.sort_values(coluna_saida, ascending =False)
    # Com ascending=False, a linha de maior saída vem primeiro, e é ela que fica.
    df_mov = df_mov.drop_duplicates(subset="codigo", keep="first")
    print("sem duplicatas:", df_mov.shape)

    # 7. Organiza e reinicia o índice
    df_mov = df_mov.sort_values("codigo").reset_index(drop=True)

    return df_mov
