
import pandas as pd

def tratar_itens():
    # 1. Leitura
    df_itens = pd.read_excel(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_originais\itens.xlsx",dtype={"codigo":str},)
    # 'dtype={"codigo":str},' = linha que diz que o tipo é string 'texto'


    print("lido, quantidade de linhas e de colunas:", df_itens.shape)

    # 2. Remove linhas sem código
    df_itens = df_itens.dropna(subset=["codigo"])
    # subset = remove linhas vazias, usando como critério a coluna código
    print("sem vazios:", df_itens.shape)

    # 3. Padroniza texto
    df_itens['codigo'] = df_itens['codigo'].str.strip()
    df_itens["descricao"] = (
        df_itens["descricao"]
        .str.strip()
        .str.upper()
        .str.replace("ARROS","ARROZ")
    )
    print("padronizado:", df_itens.shape)

    # 4. Mantém só códigos numéricos
    df_itens = df_itens[df_itens['codigo'].str.isdigit()] 
    # Mantém só as linhas cujo código tem apenas dígitos
    # .str.isdigit() devolve True/False por linha; o df[...] filtra pelos True
    print("só códigos numéricos:", df_itens.shape)

    # 5. Remove duplicatas
    df_itens = df_itens.drop_duplicates(subset="codigo", keep="first")
    # remove duplicidade e mantem o primeiro registro
    print("sem duplicatas:", df_itens.shape)

    # 6. Reorganiza o índice
    df_itens = df_itens.reset_index(drop= True)

    return df_itens

    # exemplo de saídas

    # (33, 2) = (linhas, colunas)
    # 33 = quantidade de linhas
    # 2  = quantidade de colunas (codigo e descricao)









