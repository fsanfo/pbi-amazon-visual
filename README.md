# pbi-amazon-visual

## Visao Geral
Este projeto apresenta uma solucao viavel para reproduzir o famoso trending 6-12 da Amazon utilizando visuais nativos do Power BI.

## Contexto do 6-12 (Amazon)
O 6-12 da Amazon combina duas visoes no mesmo acompanhamento:
- Historico de 12 meses para leitura de contexto e sazonalidade.
- Tendencia das ultimas 6 semanas para destacar variacoes recentes.

Essa combinacao ajuda a acelerar a tomada de decisao, com foco em leitura rapida do desempenho e identificacao de mudancas relevantes no curto prazo.

## Objetivo do Projeto
Demonstrar como montar esse padrao analitico no Power BI com:
- Modelagem simples e escalavel.
- Medidas DAX para acumulados, comparativos e variacoes.
- Eixo customizado para exibir semanas, espacador e meses no mesmo visual.
- Uso exclusivo de visual nativo (sem custom visual de marketplace).

## Estrutura do Repositorio
- data/
  - gen_data.py: gerador de dados de vendas para simulacao.
  - dados_vendas.csv: base de dados gerada para alimentar o modelo.
- report.pbix: arquivo do relatorio Power BI.

## Resultado Esperado
Um painel com leitura de trend no formato 6-12, permitindo:
- Entender o comportamento historico dos ultimos 12 meses.
- Enxergar o movimento recente nas ultimas 6 semanas.
- Apoiar decisoes mais rapidas e assertivas.
