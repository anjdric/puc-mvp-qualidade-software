"""Application factory da API de análise de crédito.

Uso o padrão application factory: em vez de uma variável `app` global criada na
importação, a função `create_app` monta uma aplicação nova a cada chamada. Isso me
deixa criar uma aplicação de teste com banco em memória sem afetar a de
desenvolvimento, e concentra num só lugar a ligação entre as peças
(a "composition root" da injeção de dependência).
"""

import logging
import os
from pathlib import Path

from flask import make_response
from flask_cors import CORS
from flask_openapi3 import Info, OpenAPI, Server
from pydantic import ValidationError

from credito_api.config import CONFIGURACOES, Config
from credito_api.extensions import db
from credito_api.logging_config import configurar_logging
from credito_api.ml.classificador import ClassificadorCredito
from credito_api.ml.validacao import ModeloReprovadoError, ResultadoValidacao, validar_arquivo
from credito_api.repositories.analise_repository import AnaliseRepository
from credito_api.repositories.cotacao_repository import CotacaoRepository
from credito_api.routes.analises import analises_bp
from credito_api.routes.documentacao import documentacao_bp
from credito_api.routes.modelo import modelo_bp
from credito_api.routes.referencias import referencias_bp
from credito_api.schemas.erro import ErroCampo, ErroResposta
from credito_api.seguranca.pseudonimizacao import Pseudonimizador
from credito_api.services.analise_service import AnaliseNaoEncontradaError, AnaliseService
from credito_api.services.conversao_service import ConversaoService, CotacaoIndisponivelError

logger = logging.getLogger(__name__)

VERSAO_API = "1.0.0"

INFO = Info(
    title="API de Análise de Risco de Crédito",
    version=VERSAO_API,
    description=(
        "MVP da sprint **Qualidade de Software, Segurança e Sistemas Inteligentes** (PUC-Rio).\n\n"
        "A API carrega um modelo de machine learning (SVM treinado no dataset German Credit da UCI) "
        "e classifica o risco de crédito de um cliente como **bom pagador** ou **mau pagador**.\n\n"
        "Por segurança, o nome do cliente não é armazenado: ele vira um pseudônimo HMAC-SHA256 "
        "e um nome abreviado (primeiro nome e iniciais)."
    ),
)

SERVIDORES = [Server(url="http://localhost:5000", description="Desenvolvimento local")]


def create_app(ambiente: str | None = None, **sobrescritas) -> OpenAPI:
    """Crio e configuro a aplicação.

    `ambiente` escolhe a classe de configuração (desenvolvimento, producao ou teste).
    `sobrescritas` permite trocar uma configuração pontual, o que uso nos testes.
    """
    ambiente = ambiente or os.getenv("AMBIENTE", "desenvolvimento")

    app = OpenAPI(
        __name__,
        info=INFO,
        servers=SERVIDORES,
        validation_error_model=ErroResposta,
        validation_error_callback=_resposta_de_validacao,
    )
    app.config.from_object(CONFIGURACOES[ambiente])
    app.config.update(sobrescritas)
    Config.validar(app.config)

    # A pasta instance guarda o banco SQLite; crio se ainda não existir.
    Path(app.instance_path).mkdir(exist_ok=True)

    configurar_logging("WARNING" if app.testing else "INFO")
    CORS(app, origins=app.config["CORS_ORIGENS"])
    db.init_app(app)

    _registrar_servicos(app)
    _registrar_rotas(app)
    _registrar_tratamento_de_erros(app)

    # Crio as tabelas uma única vez, na subida, e não a cada requisição,
    # e gravo a cotação de referência do DM se o banco ainda não tiver uma.
    with app.app_context():
        db.create_all()
        app.extensions["conversao_service"].garantir_cotacao_inicial()

    return app


def _resposta_de_validacao(erro: ValidationError):
    """Devolvo os erros de validação no formato padrão da API.

    O padrão do pydantic ecoa o valor recebido em cada erro, o que devolveria o nome
    do cliente na resposta. Aqui eu mando só o campo e o motivo.
    """
    resposta = ErroResposta(
        mensagem="Dados inválidos",
        erros=[ErroCampo(campo=".".join(map(str, item["loc"])), mensagem=item["msg"]) for item in erro.errors()],
    )
    return make_response(resposta.model_dump(), 422)


def _registrar_servicos(app: OpenAPI) -> None:
    """Monto o serviço com as dependências concretas. O modelo é carregado uma vez só."""
    classificador = ClassificadorCredito(app.config["CAMINHO_MODELO"], app.config["CAMINHO_METADADOS"])
    validacao = _validar_modelo(classificador, app.config["CAMINHO_DADOS_REFERENCIA"])
    app.extensions["analise_service"] = AnaliseService(
        classificador=classificador,
        repositorio=AnaliseRepository(),
        pseudonimizador=Pseudonimizador(app.config["CHAVE_PSEUDONIMIZACAO"]),
        validacao=validacao,
    )
    app.extensions["conversao_service"] = ConversaoService(repositorio=CotacaoRepository())


def _validar_modelo(classificador: ClassificadorCredito, caminho_dados: Path) -> ResultadoValidacao:
    """Trava automática da subida: confiro o modelo contra os critérios da US01 antes de servir.

    Não depende de ninguém lembrar de rodar o PyTest. Se o modelo for reprovado, a API
    sobe (para o analista ver o motivo em /api/v1/modelo), mas a rota de análise
    responde 503 e nenhum cliente é classificado por ele.
    """
    if not Path(caminho_dados).exists():
        resultado = ResultadoValidacao(metricas={}, falhas=[f"dados de referência não encontrados em {caminho_dados}"])
    else:
        resultado = validar_arquivo(classificador, caminho_dados)

    if resultado.aprovado:
        logger.info("Modelo aprovado nos critérios da US01: %s", resultado.metricas)
    else:
        logger.error("Modelo REPROVADO nos critérios da US01 e bloqueado: %s", "; ".join(resultado.falhas))
    return resultado


def _registrar_rotas(app: OpenAPI) -> None:
    app.register_api(documentacao_bp)
    app.register_api(analises_bp)
    app.register_api(modelo_bp)
    app.register_api(referencias_bp)


def _registrar_tratamento_de_erros(app: OpenAPI) -> None:
    """Traduzo exceções de domínio para respostas HTTP num lugar só."""

    @app.errorhandler(AnaliseNaoEncontradaError)
    def analise_nao_encontrada(erro: AnaliseNaoEncontradaError):
        return ErroResposta(mensagem=str(erro)).model_dump(), 404

    @app.errorhandler(ModeloReprovadoError)
    def modelo_reprovado(erro: ModeloReprovadoError):
        return ErroResposta(mensagem=str(erro)).model_dump(), 503

    @app.errorhandler(CotacaoIndisponivelError)
    def cotacao_indisponivel(erro: CotacaoIndisponivelError):
        return ErroResposta(mensagem=str(erro)).model_dump(), 503
