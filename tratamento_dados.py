"""
tratamento_dados.py
Arquivo principal do projeto de análise de dados.

Fluxo do programa:

    1 - Trata cada planilha (itens, recebimento e movimentação) em sequência.
    2 - Junta as planilhas através do pd.merge()
    3 - Gera uma planilha unificada com tratamento de dados, 'dados_tratados/'

"""

import pandas as pd
from pathlib import Path
# Importa a a classe Path, que trabalha com caminhos de arquivos e pastas de maneira 
# mais simples e organizada.

pasta_tratados = Path(r"C:\Users\hugop\OneDrive\Desktop\Analise de Dados\dados_tratados")

# importação de arquvivos e funções
from tratamento_itens import tratar_itens
from recebimento import tratar_recebimento
from movimentacao import tratar_movimentacao

""" 1 - Trata cada planilha (itens, recebimento e movimentação) em sequência."""""

def main():
    # variável para armazenar as funções
    itens = tratar_itens()
    recebimento = tratar_recebimento()
    movimentacao =  tratar_movimentacao()

    # O código só cria a 'dados_tratados' se ela não existir
    pasta_tratados.mkdir(exist_ok=True)

    # O merge é usado com duas planilhas apenas, como possui três planilhas,
    # é feito a unificação usando duas e depois é utilizado a unificada junto com uma nova,
    # com isso, as três estarão unificadas
    df_integrado = pd.merge(
        itens,
        recebimento,
        on = "codigo",
        how ='left'
    )

    df_integrado = pd.merge(
        df_integrado,
        movimentacao,
        on = "codigo",
        how="left"
    )

    # Exporta a base integrada
    df_integrado.to_excel(
        pasta_tratados / "base_integrada.ods",
        index= False,
        engine ="odf" 
        )
    print("\nBase integrada exportada com sucesso!")

     # Verificação da base integrada
    print("\nBase integrada:")
    print(df_integrado.head(10))

    print("\nDimensões finais:")
    print(df_integrado.shape)

    print("\nValores nulos:")
    print(df_integrado.isnull().sum())


    

    print("\nDados integrados:")
    print(df_integrado.head())

    print("\nDimensões do DataFrame:")
    print(df_integrado.shape)

    print("\nColunas:")
    print(df_integrado.columns)

    # salva planilhas tratadas
    itens.to_excel(pasta_tratados/ "itens_tratados.ods", index=False, engine='odf')
    recebimento.to_excel(pasta_tratados/ "recebimento_tratado.ods", index=False, engine="odf")
    movimentacao.to_excel(pasta_tratados/ "movimentacao_tratada.ods", index=False, engine="odf")
    print("\n" + "=" * 60)

    # laço criado para imprimir detalhe dos itens das três planilhas, através do código que integra as três
    for nome, df in [('itens', itens), ("recebimento", recebimento), ("movimentação", movimentacao)]:
        print(nome, df.shape, df['codigo'].dtype)

    """ 2 - Junta as planilhas através do pd.merge() """
   
    # verificando colunas para saber como iniciar a integração com o merge
    print(itens.columns)
    print(recebimento.columns)

    print("códigos únicos:")
    print(itens['codigo'].nunique())
    print(recebimento['codigo'].nunique())

    print("\nCódigos duplicados: ")
    print(itens['codigo'].duplicated().sum())
    print(recebimento['codigo'].duplicated().sum())

    print(itens[itens['codigo'].duplicated(keep=False)])
    print(recebimento[recebimento['codigo'].duplicated(keep=False)])

    print("\nVisualização da movimentação:")
    print(movimentacao.head())

    print("\nDimensões:")
    print(movimentacao.shape)

    print("\nColunas:")
    print(movimentacao.columns)

    print("\nCódigos únicos:")
    print(movimentacao["codigo"].nunique())

    print("\nCódigos duplicados:")
    print(movimentacao["codigo"].duplicated().sum())

    
if __name__ == "__main__":
    main()

# indica que se o arquivo estiver sendo executado de forma diretamente, o códiog a baixo
# (main), será executado. 

