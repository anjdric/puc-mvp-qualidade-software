"""Rota de dados de referência para a tela: hoje, a conversão de DM para real."""

from flask import current_app
from flask_openapi3 import APIBlueprint, Tag

from credito_api.schemas.conversao import ConversaoResposta
from credito_api.schemas.erro import ErroResposta

tag_referencias = Tag(name="Referências", description="Dados de apoio exibidos na tela")

referencias_bp = APIBlueprint("referencias", __name__, url_prefix="/api/v1/referencias", abp_tags=[tag_referencias])


@referencias_bp.get(
    "/conversao-dm",
    summary="Consultar a conversão de DM para real",
    description=(
        "Converte valores de referência do dataset, que estão em marcos alemães (DM), para reais. "
        "A conversão é nominal e sem correção de inflação: serve só para dar noção de grandeza."
    ),
    responses={200: ConversaoResposta, 503: ErroResposta},
)
def consultar_conversao():
    tabela = current_app.extensions["conversao_service"].tabela_de_referencia()
    return ConversaoResposta.model_validate(tabela).model_dump(mode="json"), 200
