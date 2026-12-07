# MVP Análise de Risco de Crédito

MVP da sprint **Qualidade de Software, Segurança e Sistemas Inteligentes** da Pós-graduação em Engenharia de Software da PUC-Rio.

O projeto tem duas partes. Na primeira, um notebook treina e compara quatro algoritmos de classificação no dataset German Credit e exporta o melhor deles. Na segunda, uma aplicação full stack usa esse modelo: o analista informa o perfil do cliente no front-end React, a API Flask classifica o risco como **baixo** ou **alto** e registra a análise sem guardar o nome do cliente.

O modelo escolhido é um **SVM com kernel RBF**, com acurácia balanceada de 0,757 no teste, 80% dos maus pagadores identificados e 71% dos bons aprovados. Um teste PyTest impede a implantação de qualquer modelo abaixo desses critérios.

![Tela principal](docs/architecture/imagens/06-tela-principal.png)

## Entregáveis

| Item do enunciado | Onde está |
|---|---|
| Notebook (Colab) com carga por URL, holdout, normalização e padronização, KNN, Árvore, Naive Bayes, SVM, otimização, comparação e exportação | [`notebook/mvp_analise_credito.ipynb`](notebook/mvp_analise_credito.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/anjdric/puc-mvp-qualidade-software/blob/main/notebook/mvp_analise_credito.ipynb) |
| Aplicação full stack com o modelo embarcado no back-end | [`backend/`](backend/) e [`frontend/`](frontend/) |
| Teste PyTest que barra um modelo abaixo dos requisitos | [`backend/tests/test_desempenho_modelo.py`](backend/tests/test_desempenho_modelo.py) |
| Reflexão sobre desenvolvimento seguro | Seção 10 do notebook e seção 10 do [documento de arquitetura](docs/architecture/documento-arquitetura.md) |
| Análise de resultados | Seção 11 do notebook e [relatório de métricas](docs/relatorios/relatorio-metricas-modelos.md) |
| Documentação e decisões | [Documento de arquitetura](docs/architecture/documento-arquitetura.md) ([PDF](docs/architecture/entrega/MVP-Analise-Credito-Documento-de-Arquitetura-v1.0.pdf)) e ADR-001 a ADR-009 |
| Vídeo de até 3 minutos | Link a ser incluído aqui · [roteiro](docs/roteiro/roteiro-video.md) |

## Estrutura do repositório

```
puc-mvp-qualidade-software/
├─ notebook/        treinamento, comparação e exportação do modelo (Colab)
├─ backend/         API Flask com o modelo embarcado, banco SQLite e testes PyTest
├─ frontend/        interface React + Vite
├─ docs/            documento de arquitetura, ADRs, relatório de métricas e roteiro do vídeo
├─ scripts/         geração dos diagramas e do PDF da documentação
└─ data/            cópia local do dataset original (o notebook carrega por URL)
```

## Como executar

### Pré-requisitos

| Ferramenta | Versão |
|---|---|
| Python | 3.12 ou superior |
| Node.js | 20.19+ ou 22.12+ |
| Git | qualquer versão recente |

```bash
git clone https://github.com/anjdric/puc-mvp-qualidade-software.git
cd puc-mvp-qualidade-software
```

### 1. Notebook

Abra o [notebook no Colab](https://colab.research.google.com/github/anjdric/puc-mvp-qualidade-software/blob/main/notebook/mvp_analise_credito.ipynb) e use **Ambiente de execução > Executar tudo**. O dataset é carregado por URL e a execução leva menos de um minuto. O modelo já exportado está versionado no back-end, então não é preciso rodar o notebook para usar a aplicação.

### 2. Back-end (terminal 1)

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate                 # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env                 # Linux/macOS: cp .env.example .env
python -c "import secrets; print(secrets.token_hex(32))"
```

Cole a chave gerada em `CHAVE_PSEUDONIMIZACAO`, no arquivo `.env`, e suba a API:

```bash
flask run
```

A API fica em `http://localhost:5000`. A raiz redireciona para a documentação OpenAPI, com Swagger, ReDoc e RapiDoc.

Para rodar os testes, incluindo o teste de desempenho do modelo:

```bash
python -m pytest
```

### 3. Front-end (terminal 2)

```bash
cd frontend
npm install
npm run dev
```

Abra `http://localhost:5173`. O front-end chama a API em `http://localhost:5000/api/v1`; para outro endereço, copie `.env.example` para `.env.local` e ajuste `VITE_API_URL`.

### Problemas comuns

| Sintoma | Causa e solução |
|---|---|
| A API não sobe e reclama da chave | `CHAVE_PSEUDONIMIZACAO` ausente ou com menos de 32 caracteres no `backend/.env` |
| O front-end mostra erro de conexão | A API não está rodando na porta 5000, ou `CORS_ORIGENS` não inclui `http://localhost:5173` |
| Aviso de versão do scikit-learn | O ambiente não usa a versão do `requirements.txt`; recrie a venv |
| `npm run dev` diz que a porta está em uso | Outro processo ocupa a porta 5173; encerre-o, porque a porta é fixa para combinar com o CORS |

## API

| Método | Rota | Descrição |
|---|---|---|
| POST | `/api/v1/analises` | Classifica um cliente e registra a análise |
| GET | `/api/v1/analises` | Lista as análises |
| GET | `/api/v1/analises/{id}` | Consulta uma análise |
| DELETE | `/api/v1/analises/{id}` | Remove uma análise |
| GET | `/api/v1/modelo` | Versão e métricas do modelo em uso |

## Resultado da comparação

| Algoritmo | Acurácia balanceada (teste) | Recall mau pagador | Recall bom pagador | Atende os critérios |
|---|---:|---:|---:|:---:|
| KNN | 0,676 | 0,417 | 0,936 | Não |
| Árvore de Classificação | 0,685 | 0,933 | 0,436 | Não |
| Naive Bayes | 0,738 | 0,633 | 0,843 | Não |
| **SVM** | **0,757** | **0,800** | **0,714** | **Sim** |

Critérios de aceitação (história US01): recall de mau pagador ≥ 0,70, recall de bom pagador ≥ 0,65 e acurácia balanceada ≥ 0,70. Detalhes no [relatório de métricas](docs/relatorios/relatorio-metricas-modelos.md).

## Documentação

| Documento | Conteúdo |
|---|---|
| [Documento de arquitetura](docs/architecture/documento-arquitetura.md) | Requisitos, C4, 4+1, tecnologias, segurança, qualidade, métricas e riscos |
| [ADRs](docs/architecture/) | Nove decisões registradas, de ADR-001 a ADR-009 |
| [Relatório de métricas](docs/relatorios/relatorio-metricas-modelos.md) | Comparação completa dos quatro modelos |
| [README do back-end](backend/README.md) | Estrutura, testes e como trocar o modelo |
| [README do front-end](frontend/README.md) | Estrutura e scripts |
| [README do notebook](notebook/README.md) | Seções e arquivos gerados |

## Tecnologias

Python, scikit-learn, pandas, Flask, flask-openapi3, pydantic, SQLAlchemy, SQLite, pytest, Ruff, React, Vite, ESLint e Prettier. As versões estão na seção 8 do documento de arquitetura.

## Dataset

HOFMANN, H. *Statlog (German Credit Data)*. UCI Machine Learning Repository, 1994. https://doi.org/10.24432/C5NC77. Licença CC BY 4.0.

---

Paulo Cesar Luna — CTO, Software Engineer and Solution Architect
