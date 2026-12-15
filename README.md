## 📅 Cronograma de desenvolvimento do projeto

### 1. Importação e integração dos dados — 27/11/2026

**Status: Concluído**

- [x] Importação das três planilhas utilizando Pandas.
- [x] Leitura e visualização dos DataFrames.

### 2. Tratamento e preparação dos dados — 28/11/2026

**Status: Concluído**

- [x] Investigar e tratar dados duplicados.
- [x] Identificar e tratar colunas redundantes.
- [x] Verificar valores ausentes.
- [x] Identificar e corrigir inconsistências.
- [x] Padronizar formatos e tipos de dados.
- [x] Integração das planilhas utilizando `pd.merge()`.
- [x] Unificar os scripts em um arquivo apenas: `tratamento_dados.py`.

### 3. Análise exploratória dos dados (EDA)

**Status: Em andamento**

- [x] Gerar estatísticas descritivas utilizando `describe()`.
- [x] Calcular média, mediana e desvio padrão.
- [x] Identificar os itens com maiores variações de estoque.
- [x] Investigar a influência de valores extremos sobre a média.
- [x] Calcular quartis e amplitude interquartil (IQR).
- [x] Interpretar os primeiros resultados estatísticos.
- [ ] Identificar e investigar possíveis outliers pelo método IQR.
- [ ] Analisar correlações entre variáveis.
- [ ] Investigar a distribuição dos dados.
- [ ] Investigar variações negativas e possíveis causas operacionais.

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
├── recebimento.py
├── movimentacao.py
├── main.py
├── eda.py
└── README.md
```

**Observação:** O cronograma e a estrutura do projeto poderão ser atualizados conforme o desenvolvimento das atividades e os desafios encontrados durante o tratamento e a análise dos dados.