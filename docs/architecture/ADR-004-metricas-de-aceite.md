# ADR-004: Acurácia balanceada e recall por classe como critérios de aceite

**Data:** 06/12/2026 · **Status:** ✅ Aceita · **Tipo:** Qualidade do modelo

## 1. Contexto

A base é desbalanceada (70% bons, 30% maus pagadores), então um modelo que aprova todo mundo tem 70% de acurácia sem servir para nada. A documentação do dataset também diz que aprovar um mau pagador custa 5 vezes mais do que negar crédito a um bom.

## 2. Decisão

### D1. Acurácia balanceada e recall por classe como critérios de aceite

- Seleciono o modelo pela **acurácia balanceada** na validação cruzada estratificada de 10 folds.
- Defino os critérios de aceitação da história US01 em formato BDD: **recall de mau pagador ≥ 0,70**, **recall de bom pagador ≥ 0,65** e **acurácia balanceada ≥ 0,70**.
- O modelo é escolhido pela validação cruzada, nunca pelo resultado no conjunto de teste.

## 3. Alternativas descartadas

| Alternativa | Por que descartei |
|---|---|
| Acurácia simples | um modelo que aprova todos teria 0,70 sem servir para nada |
| Recall ≥ 0,90 por classe, como no exemplo da aula | inalcançável neste dataset; nenhum dos quatro modelos chega perto |
| Escolher pelo resultado no conjunto de teste | vazaria o teste para a seleção e o resultado final deixaria de ser honesto |

## 4. Consequências

- O critério mais exigente fica justamente no erro mais caro.
- Os limites ficam abaixo dos 90% do exemplo da aula, porque a literatura reporta acurácia entre 0,70 e 0,78 para este dataset. Deixei folga em relação ao resultado obtido, porque o teste tem só 200 clientes e as métricas oscilam.

## Fontes

- Documentação do dataset Statlog German Credit (matriz de custo 5:1), UCI
- scikit-learn: `balanced_accuracy_score`. https://scikit-learn.org/stable/modules/model_evaluation.html
