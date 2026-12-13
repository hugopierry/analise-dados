"""
Módulo principal (main), responsável por orquestrar o fluxo de execução do projeto.
Coordena a chamada dos módulos de tratamento das planilhas de itens, recebimento e movimentação, 
gerando os respectivos arquivos tratados.
Posteriormente, realiza a integração das três bases de dados por meio do método `pd.merge()`, 
consolidando as informações em uma única planilha.
"""