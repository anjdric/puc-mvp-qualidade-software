# ADR-008: Pseudonimizar o cliente com HMAC-SHA256

**Data:** 06/12/2026 · **Status:** ✅ Aceita · **Tipo:** Segurança

## 1. Contexto

O analista precisa identificar a análise de um cliente, mas o nome não é necessário para a predição e não deve ficar armazenado.

## 2. Decisão

### D1. Pseudonimizar o cliente com HMAC-SHA256

- A API recebe o nome, mas **não o armazena**. Grava um **pseudônimo HMAC-SHA256** do nome normalizado (sem acento, minúsculo) e um **nome abreviado** para exibição: o primeiro nome inteiro e as iniciais do resto ("Paulo Cesar Luna" vira "Paulo C. L."; "Maria da Silva" vira "Maria S.", porque as partículas da, de, do, das, dos e "e" não viram inicial).
- A chave do HMAC vem da variável de ambiente `CHAVE_PSEUDONIMIZACAO`, com no mínimo 32 caracteres. Sem ela, a API não sobe.
- Logs e respostas de erro não contêm dados pessoais.

## 3. Alternativas descartadas

| Alternativa | Por que descartei |
|---|---|
| Gravar o nome em claro | viola a minimização e expõe o cliente num vazamento |
| SHA-256 sem chave | nomes são previsíveis e podem ser descobertos por força bruta |
| Criptografia reversível do nome | não há caso de uso que precise recuperar o nome |

## 4. Consequências

- Um vazamento do banco não revela nomes. Sem a chave, não dá para testar nomes por força bruta, como daria com um SHA-256 simples.
- Ainda é possível agrupar análises do mesmo cliente pelo pseudônimo.
- Se a chave for perdida ou trocada, os pseudônimos antigos deixam de corresponder aos novos.

## Fontes

- RFC 2104: *HMAC: Keyed-Hashing for Message Authentication*
- Lei nº 13.709/2018 (LGPD), art. 5º, III e art. 13, §4º (pseudonimização)
