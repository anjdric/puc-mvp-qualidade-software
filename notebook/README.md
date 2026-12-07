# Notebook de machine learning

[`mvp_analise_credito.ipynb`](mvp_analise_credito.ipynb) é o relatório completo da construção do modelo.

[Abrir no Google Colab](https://colab.research.google.com/github/anjdric/puc-mvp-qualidade-software/blob/main/notebook/mvp_analise_credito.ipynb)

O notebook roda do início ao fim sem nenhuma configuração: o dataset é carregado direto da UCI por URL. A execução leva menos de um minuto.

## Seções

1. Definição do problema (história de usuário, critérios BDD, ML Canvas)
2. Carga e entendimento dos dados
3. Preparação e minimização de dados
4. Holdout estratificado
5. Normalização e padronização em pipelines
6. Linha de base: KNN, Árvore, Naive Bayes e SVM
7. Otimização de hiperparâmetros (GridSearchCV)
8. Avaliação, comparação e custo dos erros
9. Exportação do modelo
10. Desenvolvimento seguro aplicado ao problema
11. Análise dos resultados e conclusão

## Arquivos gerados

O Colab baixa um único arquivo, `artefatos_modelo_credito.zip`, com os três artefatos já nas pastas de destino. Basta extraí-lo na raiz do repositório.

| Arquivo | Destino no repositório |
|---|---|
| `modelo_credito.joblib` | `backend/credito_api/ml/artefatos/` |
| `modelo_credito.metadata.json` | `backend/credito_api/ml/artefatos/` |
| `dados_teste_referencia.csv` | `backend/tests/dados/` |

No Colab, o notebook oferece o download dos três arquivos no final da seção 9.
