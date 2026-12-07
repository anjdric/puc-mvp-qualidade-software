# ADR-001: Registrar decisões de arquitetura em ADRs

**Data:** 06/12/2026 · **Status:** ✅ Aceita · **Tipo:** Processo

## 1. Contexto

O MVP tem decisões que não ficam óbvias lendo o código: por que este dataset, por que esta métrica, por que o modelo é embarcado. Sem registro, quem avalia o trabalho (ou eu mesmo, daqui a alguns meses) não sabe o que foi escolha consciente e o que foi acaso.

## 2. Decisão

### D1. Registrar decisões de arquitetura em ADRs

Registro cada decisão relevante como um ADR (*Architecture Decision Record*) a partir do formato de Michael Nygard, com quatro partes: **contexto, decisão, alternativas descartadas e consequências**. Os ADRs ficam em `docs/architecture/`, numerados em sequência e escritos em português. Um ADR aceito não é editado: se a decisão mudar, escrevo um novo ADR que substitui o anterior e marco o antigo como "Substituído".

## 3. Alternativas descartadas

| Alternativa | Por que descartei |
|---|---|
| Decisões só em comentários de código | ficam espalhadas e não explicam o que foi descartado |
| Documento único de arquitetura sem ADRs | mistura o estado atual com o histórico das escolhas |

## 4. Consequências

- O raciocínio por trás do projeto fica versionado junto com o código.
- Cada decisão nova custa alguns minutos de escrita.

## Fontes

- NYGARD, M. *Documenting Architecture Decisions*, 2011. https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions
