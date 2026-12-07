# Relatório de Métricas: Comparação dos Modelos de Classificação

| Item | Valor |
|---|---|
| Sistema | MVP Análise de Risco de Crédito |
| Instituição | PUC-Rio |
| Curso | Pós-graduação em Engenharia de Software |
| Sprint | Qualidade de Software, Segurança e Sistemas Inteligentes |
| Autor | Paulo Cesar Luna |
| Contato | anjdric@gmail.com |
| Dataset | Statlog German Credit Data (UCI) |
| Notebook | `notebook/mvp_analise_credito.ipynb` |
| Versão do modelo | 1.0.0 (SVM RBF) |
| Data | 06/12/2026 |

> **Nota:** todos os números deste relatório foram medidos executando o notebook com semente fixa (7). Nada aqui é estimado.

**Resumo.** Treinei e otimizei os quatro algoritmos pedidos (KNN, Árvore de Classificação, Naive Bayes e SVM) no dataset German Credit. O **SVM com kernel RBF** teve a melhor acurácia balanceada na validação cruzada (0,716) e confirmou no teste (0,757). É o **único dos quatro que atende os três critérios de aceitação** da história US01, e reduz o custo dos erros em 67% em relação a aprovar todos os clientes.

Todos os números vêm do notebook [`mvp_analise_credito.ipynb`](../../notebook/mvp_analise_credito.ipynb), executado com semente fixa (7). A escolha do modelo segue o [ADR-004](../architecture/ADR-004-metricas-de-aceite.md).

## 1. Como os modelos foram avaliados

| Item | Configuração |
|---|---|
| Dados | 1.000 clientes, 17 features (3 atributos removidos por minimização, [ADR-003](../architecture/ADR-003-dataset-e-minimizacao.md)) |
| Separação | Holdout estratificado: 800 para treino, 200 para teste (30% de maus pagadores em ambos) |
| Validação | Validação cruzada estratificada de 10 folds, só no treino |
| Pré-processamento | Pipeline com padronização ou normalização (escolhida na busca) e one-hot encoding |
| Otimização | `GridSearchCV`, métrica de seleção: acurácia balanceada |
| Escolha do modelo | Maior acurácia balanceada na validação cruzada (o teste não participa da escolha) |

## 2. Linha de base e ganho da otimização

![Ganho da otimização](imagens/01-otimizacao.png)

| Algoritmo | Linha de base (CV) | Otimizado (CV) | Ganho | Combinações testadas | Melhores hiperparâmetros |
|---|---:|---:|---:|---:|---|
| KNN | 0,594 ± 0,074 | 0,612 ± 0,070 | +0,018 | 56 | 5 vizinhos, peso por distância, distância Manhattan, padronização |
| Árvore de Classificação | 0,591 ± 0,051 | 0,673 ± 0,042 | +0,082 | 96 | profundidade 3, critério entropia, padronização |
| Naive Bayes | 0,651 ± 0,071 | 0,668 ± 0,063 | +0,016 | 20 | `var_smoothing` = 0,001, normalização |
| **SVM** | **0,690 ± 0,061** | **0,716 ± 0,075** | +0,026 | 80 | **kernel RBF, C = 0,5, gamma = 0,01, padronização** |

O maior ganho foi na árvore: sem limite de profundidade, ela decorava o treino; com profundidade 3, generaliza melhor. No SVM, o ganho veio de uma fronteira mais suave (gamma menor) e de mais regularização (C = 0,5). A padronização venceu a normalização em três dos quatro algoritmos.

## 3. Estabilidade entre os folds

![Validação cruzada](imagens/02-validacao-cruzada.png)

O SVM tem a maior mediana e é o único com a caixa majoritariamente acima de 0,70. A variação entre folds é grande em todos os modelos (cerca de ±0,06), consequência de uma base pequena: cada fold de validação tem só 80 clientes.

## 4. Desempenho no conjunto de teste

| Algoritmo | Acurácia | Acurácia balanceada | Recall bom pagador | Recall mau pagador | Precisão mau pagador | F1 mau pagador | Atende US01 |
|---|---:|---:|---:|---:|---:|---:|:---:|
| KNN | 0,780 | 0,676 | 0,936 | 0,417 | 0,735 | 0,532 | Não |
| Árvore de Classificação | 0,585 | 0,685 | 0,436 | 0,933 | 0,415 | 0,574 | Não |
| Naive Bayes | 0,780 | 0,738 | 0,843 | 0,633 | 0,633 | 0,633 | Não |
| **SVM** | 0,740 | **0,757** | 0,714 | 0,800 | 0,545 | **0,649** | **Sim** |

![Critérios de aceitação](imagens/03-criterios-aceite.png)

Cada modelo que não foi escolhido falha num critério diferente:

- **KNN** tem a maior acurácia (0,78), mas deixa passar 58% dos maus pagadores. Escolher pela acurácia simples levaria ao pior modelo para o negócio.
- **Árvore** pega 93% dos maus pagadores, mas nega crédito a 56% dos bons. Comercialmente inviável.
- **Naive Bayes** é o mais equilibrado depois do SVM, mas reconhece só 63% dos maus pagadores, abaixo do mínimo de 70%.

## 5. Custo dos erros

A documentação do dataset define que aprovar um mau pagador custa 5 e negar crédito a um bom pagador custa 1.

![Custo dos erros](imagens/04-custo-erros.png)

| Política | Maus aprovados | Bons negados | Custo |
|---|---:|---:|---:|
| Árvore de Classificação | 4 | 79 | 99 |
| **SVM** | **12** | **40** | **100** |
| Naive Bayes | 22 | 22 | 132 |
| KNN | 35 | 9 | 184 |
| Aprovar todos (sem modelo) | 60 | 0 | 300 |

SVM e árvore praticamente empatam em custo, mas a árvore chega lá negando crédito a mais da metade dos bons clientes. O SVM tem custo equivalente com metade das recusas indevidas.

## 6. Modelo escolhido: SVM

![Matriz de confusão do SVM](imagens/05-matriz-confusao-svm.png)

De 60 maus pagadores no teste, o SVM identifica 48. De 140 bons pagadores, aprova 100.

| Critério da US01 | Mínimo | SVM | Situação |
|---|---:|---:|:---:|
| Recall mau pagador | 0,70 | 0,800 | Atende |
| Recall bom pagador | 0,65 | 0,714 | Atende |
| Acurácia balanceada | 0,70 | 0,757 | Atende |

Esses três critérios são verificados a cada execução de `python -m pytest` no back-end ([ADR-009](../architecture/ADR-009-teste-de-desempenho.md)).

## 7. Pontos de atenção

- **Base pequena.** Cada cliente do teste vale 0,5 ponto percentual. Os limites do teste automatizado têm folga em relação ao resultado obtido.
- **Precisão de 0,55 para mau pagador.** Cerca de metade dos clientes marcados como alto risco é, na verdade, bom pagador. Por isso o sistema apoia a decisão do analista, mas não a substitui.
- **Viés por idade.** Clientes de até 25 anos recebem alto risco em 57% dos casos, contra 29% acima de 40 anos. Parte disso reflete a própria base, mas é um ponto a monitorar (seção 10 do [documento de arquitetura](../architecture/documento-arquitetura.md)).
- **Dados de 1994.** O modelo demonstra a solução; um uso real exigiria retreino com dados atuais.

## Fontes

- HOFMANN, H. *Statlog (German Credit Data)*. UCI Machine Learning Repository, 1994. https://doi.org/10.24432/C5NC77
- scikit-learn: *Tuning the hyper-parameters of an estimator* (GridSearchCV). https://scikit-learn.org/stable/modules/grid_search.html
- scikit-learn: *Metrics and scoring*. https://scikit-learn.org/stable/modules/model_evaluation.html

---

Paulo Cesar Luna — CTO, Software Engineer and Solution Architect
