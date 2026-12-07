# ADR-009: Teste de desempenho com dados de referência e limites no próprio teste

**Data:** 06/12/2026 · **Status:** ✅ Aceita, complementada pelo [ADR-010](ADR-010-trava-automatica-e-ci.md) · **Tipo:** Qualidade

## 1. Contexto

O enunciado pede um teste PyTest que impeça a implantação de um modelo que não atenda aos requisitos de desempenho.

## 2. Decisão

### D1. Teste de desempenho com dados de referência e limites no próprio teste

- O notebook exporta o **conjunto de teste** (200 clientes que o modelo nunca viu) como dados de referência, em `backend/tests/dados/`.
- O modelo exportado é treinado **só com o conjunto de treino**, para que o teste continue medindo desempenho em dados não vistos.
- `test_desempenho_modelo.py` verifica os três critérios da US01 e também que o modelo não responde sempre a mesma classe.
- Os **limites ficam escritos no código do teste**, e não nos metadados do modelo: assim, quem troca o modelo não consegue afrouxar a régua junto.
- Testes de contrato conferem que a API aceita exatamente as categorias que o modelo conhece, que a versão do scikit-learn é a do treino e que um modelo adulterado é recusado.

## 3. Alternativas descartadas

| Alternativa | Por que descartei |
|---|---|
| Limites lidos dos metadados do modelo | quem troca o modelo poderia afrouxar a régua junto |
| Retreinar o modelo final com 100% dos dados | o teste passaria a medir dados já vistos no treino |
| Testar só se o modelo carrega | não impede a implantação de um modelo pior |

## 4. Consequências

- Trocar o arquivo do modelo por um pior faz a suíte falhar. Como o teste dependia de alguém rodá-lo, o [ADR-010](ADR-010-trava-automatica-e-ci.md) levou a mesma validação para a subida da API e para o CI.
- Não retreino o modelo final com 100% dos dados, abrindo mão de 20% dos exemplos em troca de um teste honesto.

## Fontes

- pytest. https://docs.pytest.org/
