# ADR-007: Front-end em React com Vite

**Data:** 06/12/2026 · **Status:** ✅ Aceita · **Tipo:** Arquitetura do front-end

## 1. Contexto

O enunciado pede as tecnologias da sprint Full Stack Básico. Nessa sprint, a disciplina de Front-end Avançado ensinou React. Considerei React, Vue e HTML/CSS/JS puro.

## 2. Decisão

### D1. Front-end em React com Vite

Uso **React** com **Vite**. O formulário é montado a partir de uma configuração (`constants/camposCliente.js`), a comunicação com a API fica num serviço (`services/`) e o estado fica em hooks (`hooks/`), deixando os componentes só com a apresentação. A URL da API vem de variável de ambiente.

## 3. Alternativas descartadas

| Alternativa | Por que descartei |
|---|---|
| Vue | não foi visto no curso |
| HTML, CSS e JavaScript puros | funcionaria, mas o formulário de 17 campos e o histórico ficam mais organizados em componentes |
| Create React App | descontinuado; o Vite é o caminho indicado pela documentação do React |

## 4. Consequências

- React foi visto no curso; Vue não. Fico dentro do que o enunciado pede.
- Rodar o front exige Node.js e `npm install`, o que o HTML puro não exigiria.
- ESLint e Prettier padronizam o código.

## Fontes

- React: *Build a React app from scratch*. https://react.dev/learn/build-a-react-app-from-scratch
- Vite. https://vite.dev/guide/
