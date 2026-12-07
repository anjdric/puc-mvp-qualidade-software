# Back-end: API de Análise de Risco de Crédito

API REST em Flask que carrega o modelo exportado pelo notebook e classifica o risco de crédito de um cliente.

## Executando

Pré-requisito: **Python 3.12+**.

```bash
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env          # Linux/macOS: cp .env.example .env
```

Preencha `CHAVE_PSEUDONIMIZACAO` no `.env` com uma chave gerada assim:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

```bash
flask run
```

A API sobe em `http://localhost:5000`. Abrir a raiz leva à documentação, onde dá para escolher entre **Swagger**, **ReDoc** e **RapiDoc**:

- Swagger UI: http://localhost:5000/openapi/swagger
- ReDoc: http://localhost:5000/openapi/redoc
- RapiDoc: http://localhost:5000/openapi/rapidoc

## Rotas

| Método | Rota | Descrição |
|---|---|---|
| POST | `/api/v1/analises` | Classifica um cliente e registra a análise |
| GET | `/api/v1/analises` | Lista as análises |
| GET | `/api/v1/analises/{id}` | Consulta uma análise |
| DELETE | `/api/v1/analises/{id}` | Remove uma análise |
| GET | `/api/v1/modelo` | Versão e métricas do modelo em uso |
| GET | `/api/v1/referencias/conversao-dm` | Conversão de DM para real com a cotação gravada no banco |

O banco é um SQLite em `instance/analises.sqlite3`, com as tabelas `analises` e `cotacoes`. A cotação inicial do euro é gravada na primeira subida (`services/conversao_service.py`); para atualizá-la, basta inserir uma cotação mais recente na tabela `cotacoes`.

## Testes e qualidade

```bash
python -m pytest     # 38 testes: desempenho do modelo, trava da subida, contrato, API, pseudonimização e conversão
ruff check .         # lint
ruff format .        # formatação
```

## Estrutura

```
backend/
├─ app.py                    ponto de entrada: carrega o .env e cria a aplicação
├─ requirements.txt          dependências com versões fixadas
├─ pyproject.toml            regras do Ruff
├─ .env.example              modelo das variáveis de ambiente
├─ credito_api/
│  ├─ __init__.py            application factory (create_app) e tratamento de erros
│  ├─ config.py              configuração por ambiente
│  ├─ extensions.py          instância do SQLAlchemy
│  ├─ logging_config.py      log sem dados pessoais
│  ├─ routes/                rotas HTTP versionadas em /api/v1
│  ├─ schemas/               schemas pydantic: validação e documentação
│  ├─ services/              regra de negócio (AnaliseService)
│  ├─ repositories/          acesso ao banco (AnaliseRepository)
│  ├─ models/                entidade SQLAlchemy (Analise)
│  ├─ ml/                    adaptador do modelo e artefatos exportados pelo notebook
│  └─ seguranca/             pseudonimização HMAC-SHA256
└─ tests/
   ├─ dados/                 conjunto de teste exportado pelo notebook
   ├─ test_desempenho_modelo.py
   ├─ test_contrato_modelo.py
   ├─ test_api_analises.py
   └─ test_pseudonimizacao.py
```

A explicação das camadas e dos padrões está no [documento de arquitetura](../docs/architecture/documento-arquitetura.md).

## Trocando o modelo

1. Rode o notebook no Colab e baixe `artefatos_modelo_credito.zip` (gerado no fim da seção 9).
2. Extraia o .zip na raiz do repositório: ele já traz as pastas `backend/credito_api/ml/artefatos/` e `backend/tests/dados/`.
3. Se a versão do scikit-learn nos metadados mudou, atualize o `requirements.txt`.
4. Rode `python -m pytest`. **Só implante se todos os testes passarem.**

## Variáveis de ambiente

| Variável | Obrigatória | Descrição |
|---|---|---|
| `CHAVE_PSEUDONIMIZACAO` | Sim | Chave do HMAC que pseudonimiza o nome (mínimo de 32 caracteres) |
| `AMBIENTE` | Não | `desenvolvimento` (padrão) ou `producao` |
| `CORS_ORIGENS` | Não | Origens autorizadas, separadas por vírgula (padrão: `http://localhost:5173`) |
| `DATABASE_URL` | Não | URL do banco (padrão: SQLite em `instance/analises.sqlite3`) |
