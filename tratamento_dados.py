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


def main():
    # variável para armazenar as funções
    itens = tratar_itens()
    recebimento = tratar_recebimento()
    movimentacao =  tratar_movimentacao()

    # O código só cria a 'dados_tratados' se ela não existir
    pasta_tratados.mkdir(exist_ok=True)
    
    # salva planilhas tratadas
    itens.to_excel(pasta_tratados/ "itens_tratados.ods", index=False, engine='odf')
    recebimento.to_excel(pasta_tratados/ "recebimento_tratado.ods", index=False, engine="odf")
    movimentacao.to_excel(pasta_tratados/ "movimentacao_tratada.ods", index=False, engine="odf")
    print("\n" + "=" * 60)

    for nome, df in [('itens', itens), ("recebimento", recebimento), ("movimentação", movimentacao)]:
        print(nome, df.shape, df['codigo'].dtype)

if __name__ == "__main__":
    main()

# indica que se o arquivo estiver sendo executado de forma diretamente, o códiog a baixo
# (main), será executado. 