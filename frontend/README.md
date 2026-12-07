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
│  ├─ analiseService.js     uma função por rota de análises e modelo
│  └─ referenciaService.js  conversão de DM para real
├─ hooks/
│  ├─ useAnalises.js        estado das análises (criar, listar, remover)
│  ├─ useModelo.js          informações do modelo em uso
│  └─ useConversaoDm.js     tabela de conversão de DM para real
├─ constants/
│  ├─ camposCliente.js      definição dos campos: rótulos, explicações, limites e valores padrão
│  ├─ perfisExemplo.js      perfis reais do conjunto de teste para o "Gerar perfil"
│  └─ autoria.js            autor, contato e curso exibidos no cabeçalho e no rodapé
├─ components/              componentes de apresentação
│  ├─ Cabecalho.jsx         banner PUC-Rio MVP e nome do sistema
│  ├─ SobreDataset.jsx      explicação do dataset German Credit
│  ├─ GeradorPerfil.jsx     preenche o formulário com um perfil de bom, mau pagador ou misto
│  ├─ ModalResultado.jsx    janela centralizada com o resultado (verde ou vermelho)
│  ├─ InfoCampo.jsx         ícone de informação com a explicação de cada campo
│  ├─ TabelaConversao.jsx   referência de DM em reais
│  ├─ Rodape.jsx            rodapé fixo com a autoria
│  ├─ FormularioAnalise.jsx
│  ├─ Campo.jsx
│  ├─ ResultadoAnalise.jsx
│  ├─ PainelModelo.jsx
│  ├─ HistoricoAnalises.jsx
│  └─ MensagemErro.jsx
├─ assets/                  imagem de fundo do cabeçalho
└─ styles/global.css        identidade visual (marinho e dourado), variáveis CSS e classes BEM
```

O formulário é gerado a partir de `camposCliente.js`. Para mudar um campo, mudo só esse arquivo.
