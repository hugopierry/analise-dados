## 📅 Cronograma de desenvolvimento do projeto

### 1. Importação e integração dos dados — 27/11/2026

**Status: Concluído**

- [X] Importação das três planilhas utilizando Pandas.
- [X] Leitura e visualização dos DataFrames.

### 2. Tratamento e preparação dos dados — 28/11/2026

**Status: Em andamento**

- [X] Investigar e tratar dados duplicados.
- [ ] Identificar e tratar colunas redundantes.
- [X] Verificar valores ausentes.
- [X] Identificar e corrigir inconsistências.
- [X] Padronizar formatos e tipos de dados.
- [X] Integração das planilhas utilizando `pd.merge()`
- [X] Unificar os scripts em um arquivo apenas, 'tratamento_dados.py'


### 3. Análise exploratória dos dados (EDA)

**Status: Pendente**

- [ ] Gerar estatísticas descritivas.
- [ ] Calcular média, mediana e desvio padrão.
- [ ] Analisar correlações entre variáveis.
- [ ] Investigar a distribuição dos dados.
- [ ] Interpretar os resultados encontrados.

### 4. Visualização e apresentação dos resultados

**Status: Pendente**

- [ ] Desenvolver gráficos utilizando Matplotlib.
- [ ] Interpretar e apresentar os resultados das análises.
- [ ] Exportar as planilhas finais após o tratamento.
- [ ] Documentar as etapas e os resultados do projeto.
- [ ] Finalizar e publicar o projeto no GitHub.

---

### 5. Estrutura do projeto de análise de dados

```text
analise-dados/
│
├── dados_originais/
├── dados_tratados/
├── tratamento_itens.py
├── tratamento_recebimento.py
├── tratamento_movimentacao.py
|── tratamento_dados.py
└── README.md
```

**Observação:** O cronograma e a estrutura do projeto poderão ser atualizados conforme o desenvolvimento das atividades e os desafios encontrados durante o tratamento e a análise dos dados.