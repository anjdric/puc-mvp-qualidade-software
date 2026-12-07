# MVP Análise de Risco de Crédito — Documento de Arquitetura de Solução

| Item | Valor |
|---|---|
| Autor e responsável técnico | Paulo Cesar Luna |
| Sistema | MVP Análise de Risco de Crédito (notebook de ML, API Flask e front-end React) |
| Instituição | PUC-Rio |
| Curso | Pós-graduação em Engenharia de Software |
| Sprint | Qualidade de Software, Segurança e Sistemas Inteligentes |
| Contato | anjdric@gmail.com |
| Versão do sistema | 1.0.0 (modelo SVM 1.0.0) |
| Versão do documento | 1.1 |
| Repositório | https://github.com/anjdric/puc-mvp-qualidade-software |
| Modelos usados | C4 model · 4+1 · ADR |

> **Nota:** as afirmações deste documento citam a fonte (código, notebook ou referência externa). As métricas foram medidas executando o notebook e a suíte de testes; o que não foi medido está marcado como **NÃO VERIFICADO**.

### Controle do documento

| Versão | Data | Autor | Alteração |
|---|---|---|---|
| 1.0 | 07/12/2026 | Paulo Cesar Luna | Versão inicial para a entrega do MVP |
| 1.1 | 07/12/2026 | Paulo Cesar Luna | Contato no cabeçalho, conversão de DM salva no SQLite, rota de referências, troca do modelo pelo pacote zip e 28 testes |
| 1.2 | 07/12/2026 | Paulo Cesar Luna | Trava automática do modelo na subida da API, CI no GitHub Actions e 38 testes (ADR-010) |

### Aprovação

| Papel | Nome | Data |
|---|---|---|
| Autor | Paulo Cesar Luna | 07/12/2026 |
| Avaliação acadêmica | Professores da sprint (PUC-Rio) | Pendente |

### Sumário

1. Sumário executivo
2. Contexto e requisitos
3. Escopo, princípios e restrições
4. Visão C4
5. Pipeline de machine learning e fluxo de análise
6. Visões 4+1
7. Registro de decisões
8. Tecnologias
9. API
10. Segurança
11. Qualidade e testes
12. Métricas medidas
13. Implantação e operação
14. Riscos e evolução
15. Glossário

## 1. Sumário executivo

Construí um sistema que classifica o risco de crédito de um cliente como **baixo** (bom pagador) ou **alto** (mau pagador). O trabalho tem duas partes:

| Parte | O que faz | Onde |
|---|---|---|
| Treinamento | Compara KNN, Árvore, Naive Bayes e SVM no dataset German Credit, otimiza hiperparâmetros e exporta o melhor modelo | `notebook/` |
| Sistema | API Flask que carrega o modelo exportado, valida a entrada, classifica e registra a análise sem guardar o nome; front-end React para o analista | `backend/`, `frontend/` |

O modelo escolhido é o **SVM com kernel RBF**: acurácia balanceada de 0,757 no teste, com 80% dos maus pagadores identificados e 71% dos bons aprovados. É o único dos quatro algoritmos que atende os três critérios de aceitação da história US01. A API valida o modelo ao subir e bloqueia as análises de um modelo abaixo dos critérios; o mesmo teste roda no PyTest e no CI a cada push.

![Tela principal do sistema](imagens/06-tela-principal.png)

## 2. Contexto e requisitos

A análise de crédito manual é lenta e pouco padronizada. O MVP oferece ao analista uma classificação automática como **apoio à decisão**; a decisão final continua humana.

### 2.1 História de usuário e critérios de aceitação

> **[US01]** Como analista de crédito, quero obter a classificação automática de risco de um cliente para decidir sobre a concessão do empréstimo.

| Cenário | Dado que | Quando | Então |
|---|---|---|---|
| 1 | um mau pagador solicita um empréstimo | consulto a classificação | o sistema indica alto risco em pelo menos **70%** dos casos |
| 2 | um bom pagador solicita um empréstimo | consulto a classificação | o sistema indica baixo risco em pelo menos **65%** dos casos |
| 3 | um conjunto de clientes não vistos no treino | avalio o modelo | a acurácia balanceada é de pelo menos **0,70** |

Os três cenários são verificados por `backend/tests/test_desempenho_modelo.py`. A justificativa dos limites está no [ADR-004](ADR-004-metricas-de-aceite.md).

### 2.2 Requisitos complementares

| Tipo | Requisito |
|---|---|
| Funcional | Registrar cada análise e permitir listar, consultar e remover |
| Funcional | Exibir a versão e as métricas do modelo em uso |
| Segurança | Não armazenar o nome completo do cliente (pseudônimo e nome abreviado: primeiro nome e iniciais) |
| Segurança | Rejeitar qualquer valor fora do contrato antes de chegar ao modelo |
| Segurança | Não usar no modelo atributos que não medem a capacidade de pagar (sexo e estado civil, nacionalidade e telefone) |
| Qualidade | Impedir a implantação de um modelo abaixo dos critérios de aceitação |
| Usabilidade | Formulário com rótulos em português e valores padrão do perfil mais comum |

### 2.3 ML Canvas

| Elemento | Descrição |
|---|---|
| Proposta de valor | Análise de crédito mais rápida e padronizada, com menos inadimplência |
| Tarefa de ML | Classificação binária: bom pagador (0) ou mau pagador (1) |
| Decisão apoiada | Conceder ou negar o empréstimo |
| Fonte de dados | Statlog German Credit Data, UCI (1.000 clientes, dataset público e estático) |
| Features | 7 numéricas e 10 categóricas, sobre conta, empréstimo e perfil financeiro |
| Construção do modelo | Pipeline scikit-learn, 4 algoritmos, GridSearchCV com validação cruzada de 10 folds |
| Avaliação offline | Holdout estratificado 80/20, acurácia balanceada e recall por classe |
| Predições | Uma por requisição, síncronas, no back-end |
| Monitoramento | Teste automatizado a cada troca de modelo; versão do modelo gravada em cada análise |

### 2.4 PerSpecML

| Perspectiva | Como tratei |
|---|---|
| Objetivos | Reduzir o custo dos erros de crédito; o custo cai cerca de 67% em relação a aprovar todos |
| Usuário | O resultado mostra a confiança e avisa que não substitui a decisão humana |
| Modelo | SVM escolhido por validação cruzada, com metadados versionados |
| Dados | Desbalanceados (70/30), tratados com estratificação e `class_weight` |
| Infraestrutura | Modelo embarcado no back-end Flask, carregado uma vez na subida |
| Ética e privacidade | Minimização de atributos, pseudonimização e verificação de viés por faixa de idade |

## 3. Escopo, princípios e restrições

| Tipo | Item |
|---|---|
| No escopo | Treino e comparação de modelos, API com CRUD de análises, front-end, teste de desempenho, documentação |
| Fora do escopo | Autenticação de usuários, implantação em nuvem, retreino automático, monitoramento em produção |
| Princípio | Modelo escolhido pela validação cruzada, nunca pelo teste |
| Princípio | Dependências sempre apontando para dentro (rotas → serviço → infraestrutura) |
| Princípio | Dado pessoal só entra onde é necessário e não é armazenado |
| Restrição | Tecnologias da sprint Full Stack Básico (Flask e React) e scikit-learn |
| Restrição | Dataset não usado na disciplina, carregado por URL |
| Restrição | Entrega em repositório público até 20/12/2026, com vídeo de até 3 minutos |

## 4. Visão C4

### 4.1 Nível 1: contexto

![C4 contexto](imagens/01-c4-contexto.png)

### 4.2 Nível 2: contêineres

![C4 contêineres](imagens/02-c4-conteineres.png)

| Contêiner | Tecnologia | Responsabilidade |
|---|---|---|
| Notebook | Python, scikit-learn, Google Colab | Treinar, comparar e exportar o modelo |
| API | Flask 3, flask-openapi3, pydantic, SQLAlchemy | Validar a entrada, classificar, registrar e documentar |
| Banco | SQLite | Guardar o histórico de análises, sem o nome do cliente, e a cotação usada na conversão de DM para real |
| Front-end | React 19, Vite | Formulário, resultado, histórico e painel do modelo |

### 4.3 Nível 3: componentes da API

![C4 componentes](imagens/03-c4-componentes.png)

| Padrão | Onde | Para quê |
|---|---|---|
| Arquitetura em camadas | `routes` → `services` → `repositories` / `ml` | Separar HTTP, regra de negócio e infraestrutura |
| Application Factory | `credito_api/__init__.py` | Criar aplicações isoladas por ambiente, inclusive nos testes |
| Injeção de dependência | `AnaliseService.__init__` | Montar o serviço com colaboradores concretos num lugar só |
| Repository | `repositories/analise_repository.py` | Isolar o acesso ao banco |
| Adapter | `ml/classificador.py` | Esconder scikit-learn e joblib atrás de uma interface própria |
| DTO / Schema | `schemas/` (pydantic) | Validar a entrada e gerar o contrato OpenAPI |
| Configuração por ambiente | `config.py` | Separar desenvolvimento, produção e teste, com segredos em variáveis de ambiente |

### 4.4 Componentes do front-end

| Pasta | Responsabilidade |
|---|---|
| `src/services/` | `apiClient` (fetch, URL base, tradução de erros) e `analiseService` (uma função por rota) |
| `src/hooks/` | `useAnalises` e `useModelo`: estado e chamadas à API |
| `src/constants/` | `camposCliente`: definição dos campos, rótulos e valores padrão; o formulário é montado a partir daqui |
| `src/components/` | Só apresentação: formulário, campo, resultado, histórico, painel do modelo |
| `src/App.jsx` | Liga os hooks aos componentes |

Componentes não chamam a API nem conhecem URLs; a URL base vem de `VITE_API_URL`.

## 5. Pipeline de machine learning e fluxo de análise

### 5.1 Pipeline de treinamento

![Pipeline de ML](imagens/04-pipeline-ml.png)

O notebook exporta três artefatos: o pipeline completo (`modelo_credito.joblib`), os metadados com hash SHA-256 e versão do scikit-learn, e o conjunto de teste de referência usado pelo PyTest ([ADR-005](ADR-005-modelo-embarcado.md), [ADR-009](ADR-009-teste-de-desempenho.md)).

### 5.2 Fluxo de uma análise

![Fluxo de uma análise](imagens/05-fluxo-analise.png)

## 6. Visões 4+1

| Visão | Pergunta | Onde está |
|---|---|---|
| Lógica | Quais são as partes e responsabilidades? | Seção 4.3 (camadas e padrões) |
| Processo | O que acontece em tempo de execução? | Seção 5.2 (fluxo de uma análise) |
| Desenvolvimento | Como o código está organizado? | Monorepo `notebook/`, `backend/`, `frontend/`, `docs/` ([ADR-002](ADR-002-monorepo.md)) |
| Física | Onde cada parte roda? | Seção 13 (navegador, servidor Flask, SQLite local, Colab) |
| Cenários | Qual caso de uso guia tudo? | US01 (seção 2.1) |

## 7. Registro de decisões

| ADR | Decisão | Tipo | Status |
|---|---|---|---|
| [ADR-001](ADR-001-registrar-decisoes.md) | Registrar decisões de arquitetura em ADRs | Processo | ✅ Aceita |
| [ADR-002](ADR-002-monorepo.md) | Um único repositório para notebook, back-end e front-end | Organização do código | ✅ Aceita |
| [ADR-003](ADR-003-dataset-e-minimizacao.md) | Dataset German Credit com minimização de atributos | Dados | ✅ Aceita |
| [ADR-004](ADR-004-metricas-de-aceite.md) | Acurácia balanceada e recall por classe como critérios de aceite | Qualidade do modelo | ✅ Aceita |
| [ADR-005](ADR-005-modelo-embarcado.md) | Modelo embarcado no back-end como pipeline joblib | Integração | ✅ Aceita |
| [ADR-006](ADR-006-backend-em-camadas.md) | Back-end Flask em camadas com flask-openapi3 | Arquitetura do back-end | ✅ Aceita |
| [ADR-007](ADR-007-frontend-react-vite.md) | Front-end em React com Vite | Arquitetura do front-end | ✅ Aceita |
| [ADR-008](ADR-008-pseudonimizacao.md) | Pseudonimizar o cliente com HMAC-SHA256 | Segurança | ✅ Aceita |
| [ADR-009](ADR-009-teste-de-desempenho.md) | Teste de desempenho com dados de referência e limites no próprio teste | Qualidade | ✅ Aceita |
| [ADR-010](ADR-010-trava-automatica-e-ci.md) | Trava automática do modelo na subida da API e CI a cada push | Qualidade | ✅ Aceita |

## 8. Tecnologias

| Camada | Tecnologia | Versão |
|---|---|---|
| Treinamento | Python, scikit-learn, pandas, numpy, matplotlib | scikit-learn 1.9.1 |
| API | Flask, flask-openapi3, pydantic, flask-cors | 3.1.3 · 4.3.2 · 2.13.5 · 6.0.5 |
| Persistência | Flask-SQLAlchemy, SQLAlchemy, SQLite | 3.1.1 · 2.1.10 |
| Testes e lint (back) | pytest, Ruff | 9.1.1 · 0.16.9 |
| Front-end | React, Vite | 19.3.1 · 8.4.1 |
| Lint (front) | ESLint, Prettier | 10.16.0 · 3.10.2 |
| Ambiente | Python 3.12+, Node.js 20.19+ ou 22.12+ | — |

As versões exatas estão em `backend/requirements.txt` e `frontend/package-lock.json`.

## 9. API

| Método | Rota | Descrição | Respostas |
|---|---|---|---|
| GET | `/` | Redireciona para a documentação | 302 |
| POST | `/api/v1/analises` | Classifica um cliente e registra a análise | 201, 422 |
| GET | `/api/v1/analises` | Lista as análises, da mais recente para a mais antiga | 200 |
| GET | `/api/v1/analises/{id}` | Consulta uma análise | 200, 404 |
| DELETE | `/api/v1/analises/{id}` | Remove uma análise | 204, 404 |
| GET | `/api/v1/modelo` | Versão, algoritmo, hiperparâmetros e métricas do modelo em uso | 200 |
| GET | `/api/v1/referencias/conversao-dm` | Conversão de valores de referência de DM para real, com a cotação gravada no banco | 200, 503 |

A documentação interativa fica em `http://localhost:5000/openapi/swagger`, `/openapi/redoc` e `/openapi/rapidoc`, gerada a partir dos mesmos schemas pydantic que validam as requisições.

## 10. Segurança

Dados de crédito são dados pessoais: combinados, identificam uma pessoa e afetam a vida financeira dela. Apliquei as práticas de desenvolvimento seguro em três frentes.

### 10.1 Dados

| Prática | Como apliquei |
|---|---|
| Minimização (LGPD, art. 6º, III) | Removi sexo/estado civil, nacionalidade e telefone antes de treinar ([ADR-003](ADR-003-dataset-e-minimizacao.md)) |
| Não discriminação (LGPD, art. 6º, IX) | Sexo e estado civil e nacionalidade ficaram fora: são condições pessoais ou de origem, não de comportamento financeiro |
| Anonimização para treino | Num cenário real, os dados de treino sairiam do sistema transacional sem nome, CPF ou conta (notebook, seção 10) |
| Generalização (k-anonimato) | Idade em faixas e valor em intervalos dificultam a reidentificação pela combinação de atributos |

### 10.2 Modelo

| Risco | Mitigação |
|---|---|
| Viés contra um grupo | Medi a taxa de alto risco por faixa de idade: 57% até 25 anos contra 29% acima de 40. Fica registrado como ponto de atenção |
| Arquivo do modelo trocado ou corrompido | O back-end confere o SHA-256 dos metadados antes de carregar, porque o `joblib` executa código ao desserializar |
| Modelo pior implantado | A API valida o modelo ao subir e responde 503 nas análises se ele não atender a US01; o PyTest roda no CI a cada push ([ADR-009](ADR-009-teste-de-desempenho.md), [ADR-010](ADR-010-trava-automatica-e-ci.md)) |
| Incompatibilidade de versão | Versão do scikit-learn fixada e conferida por teste |

### 10.3 Aplicação

| Prática | Implementação |
|---|---|
| Pseudonimização | O nome vira um HMAC-SHA256 com chave secreta, mais o primeiro nome com as iniciais do resto ("Maria S."); o nome completo nunca é gravado ([ADR-008](ADR-008-pseudonimizacao.md)) |
| Validação estrita de entrada | Schemas pydantic com tipos, intervalos, categorias permitidas, padrão para o nome e `extra="forbid"` |
| Segredos fora do código | Chave em `.env` (no `.gitignore`); a API não sobe sem uma chave de pelo menos 32 caracteres |
| Erros sem eco de dados | Erros de validação devolvem só o campo e o motivo, nunca o valor enviado |
| Logs sem dados pessoais | O log registra id, classe e versão do modelo |
| CORS restrito | Só a origem configurada em `CORS_ORIGENS` |
| Dependências fixadas | Versões exatas em `requirements.txt` e `package-lock.json` |

> **Nota:** antes de um uso real eu acrescentaria autenticação dos analistas (OAuth2/JWT), HTTPS obrigatório, assinatura digital do artefato do modelo, política de retenção das análises, explicabilidade por cliente (por exemplo, SHAP, para o direito de revisão do art. 20 da LGPD) e monitoramento de deriva e de viés.

## 11. Qualidade e testes

| Arquivo | O que verifica | Por quê |
|---|---|---|
| `test_desempenho_modelo.py` | Recall de mau pagador ≥ 0,70, recall de bom pagador ≥ 0,65, acurácia balanceada ≥ 0,70, modelo não trivial | Barrar a implantação de um modelo pior |
| `test_trava_modelo.py` | A API aprova o modelo bom e bloqueia (503) um modelo ruim ou sem dados de referência | Garantir a trava mesmo sem ninguém rodar o PyTest |
| `test_contrato_modelo.py` | Categorias e features da API iguais às do modelo, versão do scikit-learn, recusa de modelo adulterado, formato da predição | Evitar que modelo e API saiam de sincronia |
| `test_api_analises.py` | CRUD, validação de entradas inválidas, ausência de dados pessoais nas respostas | Garantir o contrato HTTP e as regras de segurança |
| `test_pseudonimizacao.py` | Pseudônimo estável, dependente da chave e irreversível sem ela | Garantir a proteção do nome |
| `test_conversao.py` | Cotação gravada no SQLite, taxa fixa DM/euro e valores convertidos | Garantir que a tabela de referência em reais está correta |

São 38 testes, todos passando, e o CI do GitHub Actions roda a suíte, o Ruff, o ESLint, o Prettier e o build a cada push na `main`. O teste de contrato já se pagou no desenvolvimento: detectou que a documentação da UCI prevê a finalidade "férias", mas nenhum cliente da base tem esse valor; a API aceitava uma categoria que o modelo nunca viu, e corrigi o schema.

| Parte | Ferramenta | Comando |
|---|---|---|
| Back-end | Ruff (lint e formatação) | `ruff check .` e `ruff format .` |
| Front-end | ESLint (regras recomendadas e de hooks) | `npm run lint` |
| Front-end | Prettier | `npm run format` |

Boas práticas seguidas: nomes do domínio em português, funções curtas com uma responsabilidade, tipagem em todo o back-end, comentários que explicam o porquê, constantes nomeadas, configuração fora do código e commits no padrão Conventional Commits.

## 12. Métricas medidas

| Algoritmo | CV otimizada | Acurácia | Acurácia balanceada | Recall bom | Recall mau | Custo | Atende US01 |
|---|---:|---:|---:|---:|---:|---:|:---:|
| KNN | 0,612 | 0,780 | 0,676 | 0,936 | 0,417 | 184 | Não |
| Árvore | 0,673 | 0,585 | 0,685 | 0,436 | 0,933 | 99 | Não |
| Naive Bayes | 0,668 | 0,780 | 0,738 | 0,843 | 0,633 | 132 | Não |
| **SVM** | **0,716** | 0,740 | **0,757** | 0,714 | 0,800 | 100 | **Sim** |

Custo calculado com a matriz da documentação do dataset (aprovar um mau pagador custa 5, negar um bom custa 1). Aprovar todos custaria 300. A análise completa, com gráficos e hiperparâmetros, está no [relatório de métricas](../relatorios/relatorio-metricas-modelos.md).

| Métrica operacional | Situação |
|---|---|
| Tempo de resposta da API | **NÃO VERIFICADO** (não fiz teste de carga; o MVP roda localmente) |
| Cobertura de testes por linha | **NÃO VERIFICADO** (a suíte cobre todas as rotas e os critérios da US01) |

## 13. Implantação e operação

O MVP roda localmente: o navegador acessa o front-end Vite (porta 5173), que chama a API Flask (porta 5000), que lê o modelo do disco e grava no SQLite em `backend/instance/`. O notebook roda no Google Colab, lendo o dataset por URL. As instruções passo a passo estão no [README da raiz](../../README.md).

| Variável | Onde | Para quê |
|---|---|---|
| `CHAVE_PSEUDONIMIZACAO` | `backend/.env` | Chave do HMAC (mínimo 32 caracteres) |
| `AMBIENTE` | `backend/.env` | `desenvolvimento`, `producao` ou `teste` |
| `CORS_ORIGENS` | `backend/.env` | Origem permitida para o front-end |
| `DATABASE_URL` | `backend/.env` (opcional) | Banco diferente do SQLite padrão |
| `VITE_API_URL` | `frontend/.env` | URL base da API |

Para trocar o modelo: reexecuto o notebook, extraio na raiz do repositório o `artefatos_modelo_credito.zip` que ele gera (o pacote já traz as pastas `backend/credito_api/ml/artefatos/` e `backend/tests/dados/`) e rodo `python -m pytest`. Se o novo modelo não atender os critérios, a suíte falha, o CI fica vermelho e a API, ao subir, bloqueia as análises com 503 ([ADR-010](ADR-010-trava-automatica-e-ci.md)).

## 14. Riscos e evolução

| Risco | Impacto | Tratamento |
|---|---|---|
| Base pequena (200 clientes no teste) | Métricas oscilam; cada cliente vale 0,5 ponto percentual | Limites do teste com folga em relação ao resultado |
| Precisão de 0,55 para mau pagador | Metade dos marcados como alto risco é bom pagador | O sistema apoia o analista, não decide sozinho |
| Viés por idade | Jovens recebem alto risco com mais frequência | Medido e registrado; monitorar em uso real |
| Dados de 1994, em marcos alemães | Modelo não representa o mercado atual | Retreino com dados atuais antes de qualquer uso real |
| `joblib` executa código ao carregar | Artefato malicioso comprometeria o servidor | Hash SHA-256; assinatura digital como evolução |

## 15. Glossário

| Termo | Significado |
|---|---|
| Acurácia balanceada | Média do recall das duas classes; não é inflada pelo desbalanceamento |
| Recall | Fração dos casos de uma classe que o modelo acertou |
| Holdout | Separação de uma parte dos dados para teste final, sem uso no treino |
| Validação cruzada estratificada | Divisão do treino em k partes mantendo a proporção das classes |
| Pseudonimização | Substituir um identificador por outro que só pode ser associado à pessoa com informação guardada à parte (a chave) |
| ADR | *Architecture Decision Record*, registro curto de uma decisão de arquitetura |
| C4 | Modelo de diagramas em níveis: contexto, contêineres, componentes e código |

## Fontes

- HOFMANN, H. *Statlog (German Credit Data)*. UCI Machine Learning Repository, 1994. https://doi.org/10.24432/C5NC77
- BROWN, S. *The C4 model for visualising software architecture*. https://c4model.com
- KRUCHTEN, P. *The 4+1 View Model of Architecture*. IEEE Software, 1995
- NYGARD, M. *Documenting Architecture Decisions*, 2011
- Lei nº 13.709/2018 (LGPD)
- Documentação do scikit-learn, Flask, flask-openapi3, React e Vite (versões da seção 8)
- Código-fonte e notebook deste repositório

---

Paulo Cesar Luna — CTO, Software Engineer and Solution Architect
