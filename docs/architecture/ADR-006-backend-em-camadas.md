# ADR-006: Back-end Flask em camadas com flask-openapi3

**Data:** 06/12/2026 · **Status:** ✅ Aceita · **Tipo:** Arquitetura do back-end

## 1. Contexto

O enunciado pede as tecnologias da sprint Full Stack Básico (Flask). Na POC da sprint 1, as rotas acessavam banco e regras diretamente, a configuração tinha segredo escrito no código e o banco era criado a cada requisição.

## 2. Decisão

### D1. Back-end Flask em camadas com flask-openapi3

- **flask-openapi3** com schemas **pydantic**: a mesma classe valida a requisição e gera a documentação Swagger, ReDoc e RapiDoc. É o padrão usado no curso.
- **Rotas versionadas** em `/api/v1`.
- **Arquitetura em camadas**, cada uma com uma responsabilidade:
  - `routes/`: HTTP, valida a entrada com schemas e chama o serviço;
  - `services/`: regra de negócio, sem saber de HTTP nem de SQL;
  - `repositories/`: acesso ao banco com SQLAlchemy;
  - `ml/`: adaptador do modelo;
  - `seguranca/`: pseudonimização.
- **Application factory** (`create_app`) como ponto único onde as dependências são montadas e injetadas no serviço.
- **Configuração por ambiente** (desenvolvimento, produção, teste), com segredos vindos de variável de ambiente.
- **Tratamento de erro centralizado**, com um formato único de resposta (`mensagem` e `erros`).

## 3. Alternativas descartadas

| Alternativa | Por que descartei |
|---|---|
| Flask com flask-restful e Swagger manual, como na sprint 1 | documentação separada do código tende a ficar desatualizada |
| FastAPI | não é a tecnologia da sprint Full Stack Básico |
| Rotas acessando banco e modelo diretamente | mistura responsabilidades e dificulta testar |

## 4. Consequências

- Cada camada é testável isoladamente, e os testes da API usam banco em memória sem tocar no banco de desenvolvimento.
- Há mais arquivos do que numa API de arquivo único, o que é o custo da separação.

## Fontes

- flask-openapi3. https://luolingchun.github.io/flask-openapi3/
- Flask: *Application Factories*. https://flask.palletsprojects.com/en/stable/patterns/appfactories/
