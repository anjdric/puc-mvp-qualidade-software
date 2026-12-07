# ADR-003: Dataset German Credit com minimização de atributos

**Data:** 06/12/2026 · **Status:** ✅ Aceita · **Tipo:** Dados

## 1. Contexto

O enunciado pede um dataset de classificação que não tenha sido usado na disciplina e que seja leve de treinar. Comparei German Credit, Heart Failure, Obesity Levels e Breast Cancer Wisconsin (tamanho, formulário resultante, ângulo de segurança e esforço).

## 2. Decisão

### D1. Dataset German Credit com minimização de atributos

Uso o **Statlog German Credit Data** (UCI): 1.000 clientes, 20 atributos, classificação em bom ou mau pagador. Ele conversa com o exemplo de crédito da aula 1, gera um formulário que qualquer pessoa entende e tem dados pessoais reais, o que dá substância à parte de segurança.

Removo três atributos antes de treinar. O modelo usa as 17 features restantes.

| Atributo removido | Motivo |
|---|---|
| `sexo_estado_civil` (sexo e estado civil, num único atributo) | Condições pessoais que não medem a capacidade de pagar; mantê-las permitiria tratar de forma diferente clientes com o mesmo histórico financeiro (LGPD, art. 6º, IX, não discriminação) |
| `trabalhador_estrangeiro` (nacionalidade) | Indica a origem do cliente, não o seu comportamento financeiro (LGPD, art. 6º, IX) |
| `telefone` | Só indica se há telefone registrado; não tem relação com o risco e seria um dado coletado sem necessidade (LGPD, art. 6º, III) |

## 3. Alternativas descartadas

| Alternativa | Por que descartei |
|---|---|
| Heart Failure Clinical Records | dado de saúde é sensível e o formulário fica técnico demais para o vídeo |
| Obesity Levels | multiclasse com parte dos dados sintéticos (SMOTE), o que enfraquece a análise |
| Breast Cancer Wisconsin | já é muito usado em aula e as features não fazem sentido num formulário |
| Manter todos os 20 atributos | inclui condições pessoais e um dado sem relação com o risco de crédito |

## 4. Consequências

- A aplicação coleta menos dados pessoais (minimização, LGPD art. 6º, III).
- Abro mão de um possível ganho de desempenho vindo desses atributos.
- Os dados são de 1994, em marcos alemães: o MVP demonstra a solução, mas um uso real exigiria retreino com dados atuais.
- Outros atributos ainda podem funcionar como substitutos de idade ou gênero; por isso o notebook mede o recall por faixa de idade.

## Fontes

- HOFMANN, H. *Statlog (German Credit Data)*. UCI Machine Learning Repository, 1994. https://doi.org/10.24432/C5NC77
- Lei nº 13.709/2018 (LGPD), art. 6º, incisos III e IX
