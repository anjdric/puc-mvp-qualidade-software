![PUC-Rio MVP](docs/architecture/imagens/00-banner-puc-mvp.png)

# **PUC RIO**

## 🚀 **PROJETO MVP: ANÁLISE DE RISCO DE CRÉDITO COM MACHINE LEARNING**

**Instituição**: Pontifícia Universidade Católica do Rio de Janeiro (PUC-Rio)

**Curso**: Pós-graduação em Engenharia de Software

**Disciplina**: Sprint: Qualidade de Software, Segurança e Sistemas Inteligentes

[![CI](https://github.com/anjdric/puc-mvp-qualidade-software/actions/workflows/ci.yml/badge.svg)](https://github.com/anjdric/puc-mvp-qualidade-software/actions/workflows/ci.yml)

**Autor**: _Paulo Cesar Luna_

**Contato**: anjdric@gmail.com

---

## ⭐ Sobre o projeto

Sistema que classifica o risco de crédito de um cliente como **baixo** (bom pagador) ou **alto** (mau pagador), como apoio à decisão do analista de crédito.

Um notebook treina e compara quatro algoritmos no dataset German Credit e exporta o melhor. A API Flask carrega esse modelo e registra cada análise no SQLite **sem guardar o nome do cliente**. O analista usa a tela em React.

O modelo escolhido é um **SVM com kernel RBF**: acurácia balanceada de **0,757** no teste, **80%** dos maus pagadores identificados e **71%** dos bons aprovados. A API valida o modelo toda vez que sobe e bloqueia as análises de um modelo abaixo desses critérios; o mesmo teste roda no PyTest e no CI a cada push ([ADR-010](docs/architecture/ADR-010-trava-automatica-e-ci.md)).

![Tela principal](docs/architecture/imagens/06-tela-principal.png)

O repositório reúne **três projetos independentes**, cada um com a sua seção completa abaixo:

| Projeto | O que faz | Tecnologia | Pasta | Onde roda |
|---|---|---|---|---|
| [**Notebook de ML**](#-notebook-de-machine-learning) | Treina, compara e exporta o modelo | Python, scikit-learn, Google Colab | `notebook/` | Google Colab |
| [**Back-end**](#-back-end-api-flask) | API REST com o modelo embarcado e banco SQLite | Python, Flask, flask-openapi3, SQLAlchemy | `backend/` | http://localhost:5000 |
| [**Front-end**](#-front-end-react) | Tela do analista de crédito | React, Vite | `frontend/` | http://localhost:5173 |

## ⚡ Como rodar (resumo)

Pré-requisitos: **Python 3.12+**, **Node.js 20.19+** e **Git**.

```bash
git clone https://github.com/anjdric/puc-mvp-qualidade-software.git
cd puc-mvp-qualidade-software
```

1. Suba o **back-end** num terminal: [passo a passo](#como-rodar-o-back-end).
2. Suba o **front-end** em outro terminal: [passo a passo](#como-rodar-o-front-end).
3. Abra http://localhost:5173.

O notebook é opcional para usar a aplicação, porque o modelo treinado já está no back-end.

---

## 🧠 Notebook de Machine Learning

| | |
|---|---|
| **O que é** | Treinamento, comparação e exportação do modelo de classificação de risco |
| **Tecnologias** | Python 3.12, scikit-learn 1.9.1, pandas, NumPy, Matplotlib |
| **Arquivo** | [`notebook/mvp_analise_credito.ipynb`](notebook/mvp_analise_credito.ipynb) |
| **Dados** | German Credit (UCI), carregado por URL de [`data/german.data`](data/german.data) |
| **Algoritmos** | KNN, Árvore de Classificação, Naive Bayes e SVM, com otimização de hiperparâmetros |
| **Resultado** | SVM RBF: acurácia balanceada 0,757, recall de mau pagador 0,80 e de bom pagador 0,71 |
| **Saída** | `artefatos_modelo_credito.zip` com o modelo, os metadados e os dados de teste |
| **Documentação** | [README do notebook](notebook/README.md) · [relatório de métricas](docs/relatorios/relatorio-metricas-modelos.md) |

### Como rodar o notebook

Abra o [notebook no Colab](https://colab.research.google.com/github/anjdric/puc-mvp-qualidade-software/blob/main/notebook/mvp_analise_credito.ipynb) e use **Ambiente de execução > Executar tudo**. A primeira célula instala a mesma versão do scikit-learn do back-end; no fim, o Colab baixa o `.zip` com o modelo.

### Estrutura do notebook

- 📄 **mvp_analise_credito.ipynb**: o relatório do treinamento, já executado. Seções: (1) definição do problema, US01 e ML Canvas; (2) carga e entendimento dos dados; (3) preparação e minimização; (4) holdout; (5) normalização e padronização em pipelines; (6) linha de base; (7) otimização de hiperparâmetros; (8) avaliação e comparação; (9) exportação; (10) desenvolvimento seguro; (11) análise dos resultados.
- 📄 **README.md**: seções do notebook e o pacote de artefatos que ele gera.

#### 📂 `/data`

- 📄 **german.data**: cópia sem alterações do arquivo original da UCI (1.000 clientes, sem cabeçalho, campos separados por espaço). O notebook carrega esse arquivo por URL (raw do GitHub), porque o servidor da UCI às vezes fica fora do ar.

### Treinamento e comparação dos modelos

Todos os números abaixo saem do notebook, executado com semente fixa (7). A comparação completa está no [relatório de métricas](docs/relatorios/relatorio-metricas-modelos.md).

#### Como ler as métricas

| Métrica | O que significa neste problema |
|---|---|
| **Acurácia** | Fração de clientes classificados corretamente. Engana aqui: aprovar todo mundo já dá 0,70, porque 70% da base é bom pagador |
| **Acurácia balanceada** | Média do acerto nas duas classes. Não é inflada pelo desbalanceamento; foi a métrica usada para escolher o modelo |
| **Recall de mau pagador** | Dos clientes que de fato não pagaram, quantos o modelo marcou como alto risco. É o erro mais caro |
| **Recall de bom pagador** | Dos clientes que pagaram, quantos o modelo aprovou. Se for baixo, o banco perde bons clientes |
| **Precisão de mau pagador** | Dos clientes marcados como alto risco, quantos eram mesmo maus pagadores |
| **Custo** | Pela documentação do dataset, aprovar um mau pagador custa 5 e negar um bom custa 1 |

Critérios de aceitação da história US01, verificados pelo PyTest: **recall de mau pagador ≥ 0,70**, **recall de bom pagador ≥ 0,65** e **acurácia balanceada ≥ 0,70**.

#### 1. Distribuição das classes

![Distribuição das classes](docs/relatorios/imagens/00-distribuicao-classes.png)

A base tem 700 bons e 300 maus pagadores. Por isso uso separação **estratificada** (a proporção é mantida no treino e no teste), `class_weight="balanced"` nos modelos que aceitam e **acurácia balanceada** como métrica.

#### 2. Linha de base

![Linha de base](docs/relatorios/imagens/00-linha-de-base.png)

Cada algoritmo com os hiperparâmetros padrão, avaliado por validação cruzada estratificada de 10 partições, só no treino. O SVM já começa na frente (0,690); KNN e Árvore ficam perto de 0,59.

#### 3. Ganho da otimização de hiperparâmetros

![Ganho da otimização](docs/relatorios/imagens/01-otimizacao.png)

O `GridSearchCV` testou 252 combinações no total, incluindo a escolha entre padronização e normalização. O maior ganho foi na Árvore (+0,082): sem limite de profundidade ela decorava o treino, e com profundidade 3 generaliza melhor. O SVM terminou em 0,716 com kernel RBF, C = 0,5 e gamma = 0,01.

| Algoritmo | Linha de base (CV) | Otimizado (CV) | Melhores hiperparâmetros |
|---|---:|---:|---|
| KNN | 0,594 | 0,612 | 5 vizinhos, peso por distância, Manhattan, padronização |
| Árvore de Classificação | 0,591 | 0,673 | profundidade 3, entropia, padronização |
| Naive Bayes | 0,651 | 0,668 | `var_smoothing` = 0,001, normalização |
| **SVM** | **0,690** | **0,716** | **RBF, C = 0,5, gamma = 0,01, padronização** |

#### 4. Estabilidade entre as partições

![Validação cruzada](docs/relatorios/imagens/02-validacao-cruzada.png)

A caixa mostra a variação da acurácia balanceada nas 10 partições. O SVM tem a maior mediana e é o único com a caixa quase toda acima de 0,70. A variação é grande em todos (cerca de ±0,06), porque cada partição de validação tem só 80 clientes.

#### 5. Critérios de aceitação no teste

![Critérios de aceitação](docs/relatorios/imagens/03-criterios-aceite.png)

| Algoritmo | Acurácia | Acurácia balanceada | Recall bom | Recall mau | Atende US01 |
|---|---:|---:|---:|---:|:---:|
| KNN | 0,780 | 0,676 | 0,936 | 0,417 | Não |
| Árvore de Classificação | 0,585 | 0,685 | 0,436 | 0,933 | Não |
| Naive Bayes | 0,780 | 0,738 | 0,843 | 0,633 | Não |
| **SVM** | 0,740 | **0,757** | **0,714** | **0,800** | **Sim** |

Cada modelo descartado falha num ponto diferente: o **KNN** tem a maior acurácia mas deixa passar 58% dos maus pagadores; a **Árvore** pega 93% dos maus, mas nega crédito a 56% dos bons; o **Naive Bayes** reconhece só 63% dos maus. O **SVM** é o único que atende os três critérios.

#### 6. Custo dos erros

![Custo dos erros](docs/relatorios/imagens/04-custo-erros.png)

| Política | Maus aprovados | Bons negados | Custo |
|---|---:|---:|---:|
| Árvore de Classificação | 4 | 79 | 99 |
| **SVM** | **12** | **40** | **100** |
| Naive Bayes | 22 | 22 | 132 |
| KNN | 35 | 9 | 184 |
| Aprovar todos (sem modelo) | 60 | 0 | 300 |

SVM e Árvore quase empatam em custo, mas a Árvore chega lá negando crédito a mais da metade dos bons clientes. O SVM reduz o custo em cerca de 67% em relação a aprovar todos.

#### 7. Matriz de confusão do modelo escolhido

![Matriz de confusão do SVM](docs/relatorios/imagens/05-matriz-confusao-svm.png)

Dos 60 maus pagadores do teste, o SVM identifica 48; dos 140 bons, aprova 100. A precisão para mau pagador é 0,55: cerca de metade dos marcados como alto risco é, na verdade, bom pagador. Por isso o sistema **apoia** a decisão do analista e não a substitui.

#### Pontos de atenção

- **Base pequena:** cada cliente do teste vale 0,5 ponto percentual; os limites do PyTest têm folga em relação ao resultado.
- **Viés por idade:** clientes até 25 anos recebem alto risco em 57% dos casos, contra 29% acima de 40 anos. Está registrado e deve ser monitorado.
- **Dados de 1994:** o modelo demonstra a solução; um uso real exigiria retreino com dados atuais.

---

## ⚙️ Back-end (API Flask)

| | |
|---|---|
| **O que é** | API REST que classifica o risco com o modelo embarcado e guarda o histórico |
| **Tecnologias** | Python 3.12+, Flask 3, flask-openapi3, pydantic 2, SQLAlchemy 2, SQLite, scikit-learn 1.9.1 |
| **Pasta** | [`backend/`](backend/) |
| **Endereço** | http://localhost:5000 |
| **Documentação da API** | http://localhost:5000/openapi/swagger (Swagger) · /openapi/redoc · /openapi/rapidoc |
| **Banco** | SQLite em `backend/instance/analises.sqlite3` (tabelas `analises` e `cotacoes`) |
| **Testes** | 38 testes PyTest, incluindo o portão de qualidade do modelo e a trava da subida · padrão de código com Ruff · CI no GitHub Actions |
| **Arquitetura** | Rotas → serviços → repositórios, com o modelo isolado num adaptador |
| **Documentação** | [README do back-end](backend/README.md) |

### Como rodar o back-end

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env              # Linux/macOS: cp .env.example .env
python -c "import secrets; print(secrets.token_hex(32))"
```

Cole a chave impressa em `CHAVE_PSEUDONIMIZACAO`, no `backend/.env`, e rode:

```powershell
python -m pytest                    # 38 testes
flask run                           # API em http://localhost:5000
```

### Documentação da API (Swagger)

Com o back-end rodando, a documentação OpenAPI fica disponível em três interfaces, geradas a partir dos mesmos schemas que validam as requisições:

| Interface | Endereço |
|---|---|
| **Swagger UI** | http://localhost:5000/openapi/swagger |
| ReDoc | http://localhost:5000/openapi/redoc |
| RapiDoc | http://localhost:5000/openapi/rapidoc |
| Especificação OpenAPI (JSON) | http://localhost:5000/openapi/openapi.json |

A raiz, http://localhost:5000, redireciona para a página de escolha da documentação. As rotas estão agrupadas por tag (Análises de crédito, Modelo, Referências), cada uma com descrição, exemplos de entrada e saída e os erros possíveis (404, 422, 503). O botão **Try it out** do Swagger permite testar direto pelo navegador.

![Swagger da API](docs/architecture/imagens/08-swagger.png)

| Método | Rota | Descrição |
|---|---|---|
| POST | `/api/v1/analises` | Classifica um cliente e registra a análise no SQLite |
| GET | `/api/v1/analises` | Lista as análises |
| GET | `/api/v1/analises/{id}` | Consulta uma análise |
| DELETE | `/api/v1/analises/{id}` | Remove uma análise |
| GET | `/api/v1/modelo` | Versão e métricas do modelo em uso |
| GET | `/api/v1/referencias/conversao-dm` | Tabela de conversão de DM para real, com a cotação gravada no SQLite |

### Banco de dados (SQLite)

Fica em `backend/instance/analises.sqlite3` e é criado automaticamente na primeira subida.

| Tabela | Conteúdo |
|---|---|
| `analises` | Cada análise: nome abreviado (primeiro nome e iniciais do resto) e pseudônimo do cliente (nunca o nome completo), dados enviados ao modelo, resultado, confiança e versão do modelo |
| `cotacoes` | Cotação usada para converter DM em real: taxa fixa DM/euro, cotação do euro em reais, data e fonte |

### Estrutura do back-end

- 📄 **app.py**: ponto de entrada. Carrega o `.env` e cria a aplicação com `create_app()`.
- 📄 **requirements.txt**: dependências com versões fixadas (Python 3.12+).
- 📄 **pyproject.toml**: regras do Ruff (lint e formatação).
- 📄 **pytest.ini**: configuração dos testes.
- 📄 **.env.example**: modelo das variáveis de ambiente (`CHAVE_PSEUDONIMIZACAO`, `AMBIENTE`, `CORS_ORIGENS`).
- 📁 **instance/**: banco SQLite `analises.sqlite3`, criado na primeira subida (fora do Git).

#### 📂 `backend/credito_api/`

- 📄 **\_\_init\_\_.py**: application factory (`create_app`). Lê a configuração do ambiente, valida a chave, monta os serviços com as dependências, registra as rotas, cria as tabelas e trata os erros num ponto só.
- 📄 **config.py**: configuração por ambiente (desenvolvimento, produção e teste).
- 📄 **extensions.py**: instância do SQLAlchemy.
- 📄 **logging_config.py**: log da aplicação, sem dados pessoais.

#### 📂 `backend/credito_api/routes/` (camada HTTP)

- 📄 **analises.py**: `POST`, `GET` e `DELETE` em `/api/v1/analises`.
- 📄 **modelo.py**: `GET /api/v1/modelo`, com versão e métricas do modelo em uso.
- 📄 **referencias.py**: `GET /api/v1/referencias/conversao-dm`, tabela de DM em reais.
- 📄 **documentacao.py**: a raiz `/` redireciona para a documentação OpenAPI.

#### 📂 `backend/credito_api/schemas/` (validação e contrato)

- 📄 **analise.py**: entrada da análise (17 campos com faixas e categorias, nome do cliente com padrão de letras, campo desconhecido é rejeitado) e respostas.
- 📄 **categorias.py**: valores aceitos em cada campo categórico, iguais aos que o modelo conhece.
- 📄 **modelo.py**: resposta das informações do modelo.
- 📄 **conversao.py**: resposta da tabela de conversão de DM.
- 📄 **erro.py**: formato único de erro (`mensagem` e `erros`).

#### 📂 `backend/credito_api/services/` (regra de negócio)

- 📄 **analise_service.py**: classifica o cliente, pseudonimiza o nome e registra a análise. Não conhece HTTP nem SQL.
- 📄 **conversao_service.py**: grava a cotação inicial e calcula a tabela de DM em reais.

#### 📂 `backend/credito_api/repositories/` (acesso ao banco)

- 📄 **analise_repository.py**: salvar, listar, buscar e remover análises.
- 📄 **cotacao_repository.py**: ler a cotação mais recente e gravar cotações.

#### 📂 `backend/credito_api/models/` (tabelas)

- 📄 **analise.py**: tabela `analises` (nome abreviado, pseudônimo, dados enviados, resultado, confiança, versão do modelo).
- 📄 **cotacao.py**: tabela `cotacoes` (taxa DM/euro, euro em reais, data e fonte).

#### 📂 `backend/credito_api/ml/` (modelo)

- 📄 **classificador.py**: adaptador do modelo. É a única classe que conhece scikit-learn; confere o hash SHA-256 e a versão antes de carregar.
- 📁 **artefatos/**: `modelo_credito.joblib` (pipeline treinado) e `modelo_credito.metadata.json` (versão, métricas, features, hash).

#### 📂 `backend/credito_api/seguranca/`

- 📄 **pseudonimizacao.py**: HMAC-SHA256 do nome normalizado e geração do nome abreviado (primeiro nome e iniciais do resto).

#### 📂 `backend/tests/`

- 📄 **conftest.py**: fixtures (aplicação de teste com banco em memória, modelo, dados de referência).
- 📄 **test_desempenho_modelo.py**: o portão de qualidade. Recall de mau pagador ≥ 0,70, recall de bom pagador ≥ 0,65, acurácia balanceada ≥ 0,70 e modelo não trivial.
- 📄 **test_contrato_modelo.py**: categorias e features da API iguais às do modelo, versão do scikit-learn, recusa de modelo adulterado.
- 📄 **test_api_analises.py**: CRUD, entradas inválidas e ausência de dados pessoais nas respostas.
- 📄 **test_pseudonimizacao.py**: pseudônimo estável, dependente da chave e irreversível sem ela.
- 📄 **test_conversao.py**: cotação gravada no SQLite e valores convertidos.
- 📁 **dados/**: `dados_teste_referencia.csv`, os 200 clientes de teste exportados pelo notebook.

### Trocar o modelo treinado

O modelo fica embarcado no back-end, como o enunciado pede. A aplicação não tem tela de upload de propósito: o `.joblib` é um pickle, e carregar um pickle enviado por usuário executaria código no servidor ([ADR-005](docs/architecture/ADR-005-modelo-embarcado.md)). A troca tem dois portões automáticos: o PyTest no CI e a validação que a API faz ao subir ([ADR-009](docs/architecture/ADR-009-teste-de-desempenho.md), [ADR-010](docs/architecture/ADR-010-trava-automatica-e-ci.md)):

1. **Treinar.** Rode o notebook no Colab até o fim. No começo, ele instala a mesma versão do scikit-learn do back-end.
2. **Baixar.** No fim da seção 9, o Colab baixa um único arquivo, `artefatos_modelo_credito.zip`. Se o download não começar, baixe-o pelo painel **Arquivos** do Colab.

   | Arquivo no .zip | O que é | Pasta de destino |
   |---|---|---|
   | `modelo_credito.joblib` | Pipeline treinado: escala, one-hot e classificador | `backend/credito_api/ml/artefatos/` |
   | `modelo_credito.metadata.json` | Versão, métricas, features, versão do scikit-learn e hash SHA-256 | `backend/credito_api/ml/artefatos/` |
   | `dados_teste_referencia.csv` | Clientes do conjunto de teste, que o modelo nunca viu | `backend/tests/dados/` |

3. **Extrair na raiz do repositório.** O .zip já traz as pastas de destino:

   ```powershell
   Expand-Archive -Force $HOME\Downloads\artefatos_modelo_credito.zip .
   ```

4. **Validar.** Na pasta `backend`, rode `python -m pytest`. Se o modelo novo não atingir recall de mau pagador ≥ 0,70, recall de bom pagador ≥ 0,65 e acurácia balanceada ≥ 0,70, os testes falham, o CI fica vermelho e, mesmo que a API seja reiniciada assim, ela **bloqueia as análises** (503) até o modelo ser trocado; volte ao anterior com `git checkout -- backend/credito_api/ml/artefatos backend/tests/dados`.
5. **Reiniciar a API** (`Ctrl+C` e `flask run`). Na subida, ela confere o hash SHA-256 antes de carregar o modelo e depois valida o modelo nos 200 clientes de referência.
6. **Conferir** no painel **Modelo em uso** se a versão e as métricas são as do modelo novo e se aparece o selo **Validado**.

### Segurança

- **Minimização de dados:** três atributos do dataset ficaram fora do modelo, cada um por um motivo:
  - **Sexo e estado civil** (um único atributo no dataset): são condições pessoais e não medem a capacidade de pagar. Mantê-los permitiria tratar de forma diferente clientes com o mesmo histórico financeiro (LGPD, art. 6º, IX, não discriminação).
  - **Nacionalidade** (trabalhador estrangeiro): indica a origem do cliente, não o seu comportamento financeiro (LGPD, art. 6º, IX).
  - **Telefone**: só indica se há telefone registrado no nome do cliente; não tem relação com o risco e seria um dado coletado sem necessidade (LGPD, art. 6º, III).
- **Pseudonimização:** o nome do cliente vira um HMAC-SHA256 com chave secreta e um nome abreviado ("Paulo Cesar Luna" vira "Paulo C. L."); o nome completo nunca é gravado.
- **Validação estrita:** a API rejeita campo desconhecido, valor fora da faixa e categoria inválida, e o erro não devolve os dados enviados.
- **Integridade do modelo:** o hash SHA-256 do artefato é conferido antes de carregar.

Detalhes na seção 10 do [documento de arquitetura](docs/architecture/documento-arquitetura.md).

### Problemas comuns do back-end

| Sintoma | Causa e solução |
|---|---|
| A API não sobe e reclama da chave | `CHAVE_PSEUDONIMIZACAO` ausente ou com menos de 32 caracteres no `backend/.env` |
| Testes falham no hash ou na versão do scikit-learn | O `.joblib` e o `.metadata.json` não são do mesmo treino, ou a versão do scikit-learn difere do `requirements.txt`. Restaure com `git checkout -- backend/credito_api/ml/artefatos` |
| O PowerShell bloqueia o `Activate.ps1` | Rode antes `Set-ExecutionPolicy -Scope Process Bypass` |

---

## 🖥️ Front-end (React)

| | |
|---|---|
| **O que é** | Tela do analista: formulário do cliente, resultado, histórico, modelo em uso e conversão de DM |
| **Tecnologias** | React 19, Vite 8, CSS próprio, ESLint e Prettier |
| **Pasta** | [`frontend/`](frontend/) |
| **Endereço** | http://localhost:5173 |
| **Depende de** | Back-end rodando em http://localhost:5000 (ajustável em `VITE_API_URL`) |
| **Arquitetura** | Componentes de tela, hooks de estado e um serviço por rota da API |
| **Documentação** | [README do front-end](frontend/README.md) |

### Como rodar o front-end

Com o back-end já rodando, em outro terminal:

```powershell
cd frontend
npm install
npm run dev                         # http://localhost:5173
```

Para apontar para outra API, copie `.env.example` para `.env.local` e ajuste `VITE_API_URL`.

### Como usar

![Formulário](docs/architecture/imagens/07-tela-formulario.png)

1. Com o back-end e o front-end rodando, abra http://localhost:5173.
2. Leia a área **Sobre os dados**, que explica o dataset e por que os valores estão em DM (marcos alemães).
3. Informe o nome do cliente, só com letras (ex.: Maria da Silva). Ele não é gravado por inteiro: a API guarda só o primeiro nome com as iniciais do resto (Maria S.) e um pseudônimo.
4. Preencha o empréstimo, a situação financeira e o perfil. Cada campo tem um ícone **ⓘ** com a explicação; os valores padrão são os do perfil mais comum da base.
5. Clique em **Analisar risco**. Se algum campo estiver errado, aparece um aviso no canto da tela com a lista das pendências; os campos ficam marcados em vermelho e a página vai até o primeiro. O resultado mostra **Baixo risco** ou **Alto risco** e a confiança do modelo.
6. A análise vai para o **Histórico**, onde pode ser removida. Ao lado ficam o **Modelo em uso** e a tabela **DM em reais**, com a cotação usada e a data.

### Estrutura do front-end

- 📄 **package.json** e **package-lock.json**: dependências e scripts (`dev`, `build`, `lint`, `format`).
- 📄 **vite.config.js**: servidor na porta 5173.
- 📄 **eslint.config.js** e **.prettierrc.json**: padrão de código.
- 📄 **.env.example**: `VITE_API_URL`, o endereço da API.
- 📄 **index.html**: página única da aplicação.

#### 📂 `frontend/src/`

- 📄 **main.jsx**: ponto de entrada; carrega as fontes e o CSS.
- 📄 **App.jsx**: monta a página e liga os hooks aos componentes.
- 📁 **components/**:
  - 📄 **Cabecalho.jsx**: banner PUC-Rio MVP com a sprint e o nome do sistema.
  - 📄 **SobreDataset.jsx**: explicação do dataset German Credit e por que os valores estão em DM.
  - 📄 **FormularioAnalise.jsx**: formulário em três seções (empréstimo, situação financeira, perfil); valida antes de enviar e marca os campos com pendência.
  - 📄 **Campo.jsx**: um campo numérico ou de seleção, montado pela configuração.
  - 📄 **InfoCampo.jsx**: ícone ⓘ com a explicação do campo (mouse ou teclado).
  - 📄 **ResultadoAnalise.jsx**: resultado da última análise, com a confiança.
  - 📄 **ModalResultado.jsx**: janela centralizada que aparece ao fim da análise, verde para baixo risco e vermelha para alto risco, com o primeiro nome, a confiança e uma mensagem. Fecha pelo botão, pela tecla Esc ou com um clique fora.
  - 📄 **GeradorPerfil.jsx**: faixa "Gerar perfil (preenchimento por automação – simulação)", que preenche o formulário com um cliente real do conjunto de teste: bom pagador, mau pagador ou misto (50% para cada lado).
  - 📄 **PainelModelo.jsx**: modelo em uso e suas métricas.
  - 📄 **TabelaConversao.jsx**: valores de referência em DM e o equivalente em reais.
  - 📄 **HistoricoAnalises.jsx**: tabela das análises, com remoção.
  - 📄 **AvisoFlutuante.jsx**: aviso fixo no canto da tela (toast) com as pendências do formulário ou erros da API; cada pendência leva ao campo.
  - 📄 **Rodape.jsx**: rodapé fixo com autor, contato e curso.
- 📁 **hooks/**: `useAnalises.js` (criar, listar, remover), `useModelo.js` e `useConversaoDm.js`.
- 📁 **services/**: `apiClient.js` (fetch, URL base, erros), `analiseService.js` e `referenciaService.js` (uma função por rota).
- 📁 **validacao/**: `validarAnalise.js`, as mesmas regras do schema da API, com mensagens em português e o rótulo de cada campo.
- 📁 **constants/**: `camposCliente.js` (rótulos, explicações, limites e valores padrão de cada campo), `perfisExemplo.js` (perfis reais do conjunto de teste usados no "Gerar perfil") e `autoria.js` (autor, contato, curso).
- 📁 **styles/**: `global.css`, identidade visual em azul-marinho e dourado.
- 📁 **assets/**: imagem de fundo do cabeçalho.

### Problemas comuns do front-end

| Sintoma | Causa e solução |
|---|---|
| A tela mostra "Não consegui falar com a API" | O back-end não está rodando na porta 5000, ou `CORS_ORIGENS` não inclui `http://localhost:5173` |
| `npm run dev` diz que a porta está em uso | Outro processo ocupa a porta 5173; encerre-o, porque a porta é fixa para combinar com o CORS |
| As fontes não aparecem | Rode `npm install` de novo; as fontes vêm de pacotes npm |

---

## 📌 Documentação e arquitetura

![Contêineres](docs/architecture/imagens/02-c4-conteineres.png)

| Documento | Conteúdo |
|---|---|
| [Documento de arquitetura](docs/architecture/documento-arquitetura.md) ([PDF](docs/architecture/entrega/)) | Requisitos, C4, 4+1, tecnologias, segurança, qualidade, métricas e riscos |
| [Apresentação dos resultados (PDF)](docs/architecture/entrega/MVP-Analise-Credito-Apresentacao-Resultados.pdf) | Cada etapa do modelo, sem código: problema e critérios, dados, preparação, otimização, comparação, custo dos erros, segurança, viés e conclusão, com os gráficos e as métricas do notebook |
| [ADRs](docs/architecture/) | ADR-001 a ADR-010 |
| [Relatório de métricas](docs/relatorios/relatorio-metricas-modelos.md) | Comparação completa dos quatro modelos |
| [Roteiro do vídeo](docs/roteiro/roteiro-video.md) | Roteiro da apresentação de 3 minutos |

#### 📂 `/docs`

- 📁 **architecture/**: `documento-arquitetura.md` (C4, 4+1, segurança, qualidade, métricas, riscos), ADR-001 a ADR-010, `imagens/` com diagramas e telas e `entrega/` com os PDFs do documento de arquitetura e da apresentação dos resultados.
- 📁 **relatorios/**: `relatorio-metricas-modelos.md` e os gráficos do treinamento.
- 📁 **roteiro/**: roteiro do vídeo de 3 minutos.

#### 📂 `/scripts/documentacao`

- 📄 **gerar_diagramas.py**: gera os PNGs dos diagramas a partir dos HTML em `diagramas/`.
- 📄 **gerar_documento_pdf.py**: gera o PDF do documento de arquitetura.

#### 📂 `/` (raiz)

- 📄 **README.md**: esta documentação.
- 📄 **.gitignore**: ignora venv, `.env`, banco local, `node_modules` e build.
- 📄 **.gitattributes**: fim de linha padronizado (LF) e arquivos binários.

## 📌 Entregáveis do enunciado

| Item | Onde está |
|---|---|
| Notebook com carga por URL, holdout, normalização e padronização, KNN, Árvore, Naive Bayes, SVM, otimização, comparação e exportação | [`notebook/mvp_analise_credito.ipynb`](notebook/mvp_analise_credito.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/anjdric/puc-mvp-qualidade-software/blob/main/notebook/mvp_analise_credito.ipynb) |
| Aplicação full stack com o modelo embarcado no back-end | [`backend/`](backend/) e [`frontend/`](frontend/) |
| Teste PyTest que barra um modelo abaixo dos requisitos | [`backend/tests/test_desempenho_modelo.py`](backend/tests/test_desempenho_modelo.py), [`test_trava_modelo.py`](backend/tests/test_trava_modelo.py) e o [CI](.github/workflows/ci.yml) a cada push |
| Reflexão sobre desenvolvimento seguro | Seção 10 do notebook e seção 10 do [documento de arquitetura](docs/architecture/documento-arquitetura.md) |
| Análise de resultados | Seção 11 do notebook e [relatório de métricas](docs/relatorios/relatorio-metricas-modelos.md) |
| Documentação e decisões | [Documento de arquitetura](docs/architecture/documento-arquitetura.md) ([PDF](docs/architecture/entrega/)) e ADR-001 a ADR-010 |
| Vídeo de até 3 minutos | Link a ser incluído aqui · [roteiro](docs/roteiro/roteiro-video.md) |

## 📌 Dataset

HOFMANN, H. *Statlog (German Credit Data)*. UCI Machine Learning Repository, 1994. https://doi.org/10.24432/C5NC77. Licença CC BY 4.0. Os valores estão em marcos alemães (DM), a moeda da Alemanha antes do euro.

## 📌 Backlog

> Melhorias que ficaram fora do escopo do MVP

- [ ] Autenticação dos analistas (OAuth2/JWT)
- [ ] Explicabilidade por cliente (SHAP), para o direito de revisão da LGPD
- [ ] Monitoramento de deriva dos dados e de viés em produção
- [ ] Execução com Docker Compose

---

**Autor**: Paulo Cesar Luna — CTO, Software Engineer and Solution Architect
