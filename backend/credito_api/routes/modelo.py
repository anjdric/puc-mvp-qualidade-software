"""Rota que expõe as informações do modelo em uso.

O front-end usa esta rota para mostrar qual modelo está respondendo e com que
desempenho. É transparência para o analista, que vê com o que está lidando.
"""

from flask import current_app
from flask_openapi3 import APIBlueprint, Tag

from credito_api.schemas.modelo import ModeloResposta

tag_modelo = Tag(name="Modelo", description="Informações do modelo de machine learning em uso")

modelo_bp = APIBlueprint("modelo", __name__, url_prefix="/api/v1/modelo", abp_tags=[tag_modelo])


@modelo_bp.get("", summary="Consultar o modelo em uso", responses={200: ModeloResposta})
def consultar_modelo():
    metadados = current_app.extensions["analise_service"].informacoes_modelo()
    return ModeloResposta.model_validate(metadados).model_dump(mode="json"), 200
