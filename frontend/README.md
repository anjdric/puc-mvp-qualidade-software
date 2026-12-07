# Front-end: Análise de Risco de Crédito

Interface em React + Vite onde o analista preenche o perfil do cliente, vê a classificação do modelo e consulta o histórico.

## Executando

Pré-requisitos: **Node.js 20.19+** e a [API](../backend/README.md) rodando.

```bash
npm install
npm run dev
```

Abra `http://localhost:5173`.

Por padrão, o front chama a API em `http://localhost:5000/api/v1`. Para usar outro endereço, copie `.env.example` para `.env.local` e altere `VITE_API_URL`.

## Scripts

| Comando | O que faz |
|---|---|
| `npm run dev` | Servidor de desenvolvimento |
| `npm run build` | Build de produção em `dist/` |
| `npm run lint` | ESLint |
| `npm run format` | Prettier |

## Estrutura

```
src/
├─ main.jsx                 ponto de entrada
├─ App.jsx                  monta a página e liga hooks e componentes
├─ services/
│  ├─ apiClient.js          fetch, URL base e tratamento de erros
│  └─ analiseService.js     uma função por rota da API
├─ hooks/
│  ├─ useAnalises.js        estado das análises (criar, listar, remover)
│  └─ useModelo.js          informações do modelo em uso
├─ constants/
│  └─ camposCliente.js      definição dos campos: rótulos, limites e valores padrão
├─ components/              componentes de apresentação
│  ├─ Cabecalho.jsx
│  ├─ FormularioAnalise.jsx
│  ├─ Campo.jsx
│  ├─ ResultadoAnalise.jsx
│  ├─ PainelModelo.jsx
│  ├─ HistoricoAnalises.jsx
│  └─ MensagemErro.jsx
└─ styles/global.css        estilos com variáveis CSS e classes BEM
```

O formulário é gerado a partir de `camposCliente.js`. Para mudar um campo, mudo só esse arquivo.
