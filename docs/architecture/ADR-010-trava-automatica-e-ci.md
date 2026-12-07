# ADR-010: Trava automática do modelo na subida da API e CI a cada push

**Data:** 07/12/2026 · **Status:** ✅ Aceita · **Tipo:** Qualidade

## 1. Contexto

O [ADR-009](ADR-009-teste-de-desempenho.md) colocou os critérios da US01 num teste PyTest. Só que o teste depende de alguém lembrar de rodá-lo: quem troca o `.joblib` e reinicia a API sem rodar o PyTest coloca um modelo pior em uso, e nada impede. Um portão de qualidade que depende de disciplina manual não é um portão.

## 2. Decisão

### D1. A API valida o modelo toda vez que sobe

- Os critérios ficam num lugar só, `backend/credito_api/ml/validacao.py` (`CRITERIOS_ACEITE` e `validar`). A API e o PyTest usam a mesma função e os mesmos limites, então não têm como divergir.
- Na subida, depois de conferir o hash SHA-256, a API classifica os 200 clientes de referência e confere recall de mau pagador ≥ 0,70, recall de bom pagador ≥ 0,65, acurácia balanceada ≥ 0,70 e que o modelo não responde sempre a mesma classe.
- Se o modelo for reprovado, ou se os dados de referência estiverem faltando, a API sobe, mas **bloqueia as análises**: `POST /analises` responde **503** com o motivo. O histórico e a consulta continuam funcionando.
- `GET /modelo` traz o bloco `validacao` (aprovado, métricas medidas, critérios e falhas), e o painel **Modelo em uso** mostra o selo "Validado" ou "Modelo bloqueado".

### D2. CI no GitHub Actions a cada push e pull request na `main`

- O workflow `.github/workflows/ci.yml` roda o PyTest (incluindo o teste de desempenho e os testes da trava), o Ruff no back-end e lint, Prettier e build no front-end.
- O selo do CI fica no topo do README: um commit que troca o modelo por um pior fica vermelho no GitHub.

## 3. Alternativas descartadas

| Alternativa | Por que descartei |
|---|---|
| Só o PyTest manual (situação do ADR-009) | depende de alguém lembrar de rodar |
| Impedir a API de subir com modelo reprovado | o analista perde também o histórico; com o 503 o motivo aparece na tela |
| Limites lidos dos metadados do modelo | quem troca o modelo poderia afrouxar a régua junto |
| Validar a cada análise | custo repetido sem ganho: o modelo não muda com a API rodando |

## 4. Consequências

- Um modelo abaixo dos critérios não classifica nenhum cliente, mesmo que ninguém rode o PyTest.
- A subida da API fica alguns décimos de segundo mais lenta (200 previsões).
- Risco que permanece: quem troca o modelo também pode trocar o CSV de referência. O CI e o histórico do Git deixam essa troca visível na revisão do commit.
- Testes em `backend/tests/test_trava_modelo.py` provam que um modelo ruim é recusado com 503 e não grava nada.

## Fontes

- GitHub Actions. https://docs.github.com/actions
- pytest. https://docs.pytest.org/
