"""Rota raiz: levo quem abrir a API direto para a escolha da documentação."""

from flask import redirect
from flask_openapi3 import APIBlueprint, Tag

tag_documentacao = Tag(name="Documentação", description="Swagger, ReDoc ou RapiDoc")

documentacao_bp = APIBlueprint("documentacao", __name__, abp_tags=[tag_documentacao])


@documentacao_bp.get("/", summary="Ir para a documentação")
def raiz():
    return redirect("/openapi")
