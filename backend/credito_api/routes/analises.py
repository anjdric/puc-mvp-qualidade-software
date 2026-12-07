"""Rotas de análise de crédito (versão 1 da API).

As rotas são finas de propósito: recebem o schema já validado, chamam o serviço
e convertem o resultado para o schema de resposta. Regra de negócio aqui, não.
"""

from flask import current_app
from flask_openapi3 import APIBlueprint, Tag

from credito_api.schemas.analise import (
    AnaliseEntrada,
    AnalisePath,
    AnaliseResposta,
    ListaAnalisesResposta,
)
from credito_api.schemas.erro import ErroResposta
from credito_api.services.analise_service import AnaliseService

tag_analises = Tag(
    name="Análises de crédito",
    description="Classificação de risco de um cliente pelo modelo de ML e histórico das análises",
)

analises_bp = APIBlueprint("analises", __name__, url_prefix="/api/v1/analises", abp_tags=[tag_analises])


def _servico() -> AnaliseService:
    # O serviço é montado uma vez na factory e guardado nas extensões da aplicação.
    return current_app.extensions["analise_service"]


@analises_bp.post(
    "",
    summary="Classificar o risco de um cliente",
    responses={201: AnaliseResposta, 422: None, 503: ErroResposta},
)
def criar_analise(body: AnaliseEntrada):
    """Envio os dados do cliente ao modelo e registro a análise.

    Os valores em dinheiro vão em marcos alemães (DM), a moeda do dataset.
    O nome do cliente não é armazenado: ele vira um pseudônimo HMAC e o nome abreviado
    (primeiro nome e iniciais, como "Maria S.").
    Campos fora das faixas ou das categorias aceitas, ou campos desconhecidos,
    recebem 422 com a lista dos erros. Se o modelo carregado tiver sido reprovado
    nos critérios da US01 na subida da API, a análise é recusada com 503.
    """
    analise = _servico().analisar(body.nome_cliente, body.dados_do_modelo())
    return AnaliseResposta.model_validate(analise).model_dump(mode="json"), 201


@analises_bp.get("", summary="Listar as análises", responses={200: ListaAnalisesResposta})
def listar_analises():
    """Devolvo as análises da mais recente para a mais antiga.

    Cada item traz só o nome abreviado do cliente, nunca o nome completo.
    """
    analises = _servico().listar()
    resposta = ListaAnalisesResposta(
        total=len(analises),
        analises=[AnaliseResposta.model_validate(analise) for analise in analises],
    )
    return resposta.model_dump(mode="json"), 200


@analises_bp.get(
    "/<int:analise_id>",
    summary="Consultar uma análise",
    responses={200: AnaliseResposta, 404: ErroResposta},
)
def buscar_analise(path: AnalisePath):
    """Devolvo uma análise pelo identificador.

    Responde 404 quando a análise não existe ou já foi removida.
    """
    analise = _servico().buscar(path.analise_id)
    return AnaliseResposta.model_validate(analise).model_dump(mode="json"), 200


@analises_bp.delete(
    "/<int:analise_id>",
    summary="Remover uma análise",
    responses={204: None, 404: ErroResposta},
)
def remover_analise(path: AnalisePath):
    """Removo uma análise do histórico.

    A remoção é definitiva e não tem corpo na resposta (204). Responde 404 quando a
    análise não existe.
    """
    _servico().remover(path.analise_id)
    return "", 204
