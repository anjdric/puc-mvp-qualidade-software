# ADR-002: Um único repositório para notebook, back-end e front-end

**Data:** 06/12/2026 · **Status:** ✅ Aceita · **Tipo:** Organização do código

## 1. Contexto

Na sprint 1 eu entreguei back-end e front-end em repositórios separados. O enunciado deste MVP pede **um link de repositório** contendo notebook, aplicação full stack, teste e vídeo. Além disso, as três partes compartilham um contrato: o notebook exporta o modelo que o back-end carrega, e o front-end envia exatamente os campos que o modelo espera.

## 2. Decisão

### D1. Um único repositório para notebook, back-end e front-end

Uso um monorepo com uma pasta por parte: `notebook/`, `backend/`, `frontend/` e `docs/`. Cada parte tem seu próprio README e suas próprias dependências; o README da raiz liga tudo.

## 3. Alternativas descartadas

| Alternativa | Por que descartei |
|---|---|
| Repositórios separados para back e front, como na sprint 1 | o enunciado pede um único link, e o contrato do modelo ficaria em três lugares |
| Notebook fora do repositório (só no Colab) | o modelo exportado perderia a rastreabilidade com o código que o gerou |

## 4. Consequências

- Uma mudança no contrato do modelo (nova feature, nova categoria) entra num único commit, atualizando notebook, API e formulário juntos.
- O professor clona um único repositório.
- As partes continuam independentes para rodar: o notebook não depende do back-end e o back-end não depende do front-end.

## Fontes

- Enunciado do MVP da sprint Qualidade de Software, Segurança e Sistemas Inteligentes (PUC-Rio)
