"""Testes de integração das rotas, pelo cliente de teste do Flask."""

import pytest

URL = "/api/v1/analises"


def test_criar_analise_retorna_classificacao(cliente_http, analise_valida):
    resposta = cliente_http.post(URL, json=analise_valida)

    assert resposta.status_code == 201
    corpo = resposta.get_json()
    assert corpo["rotulo"] in ("bom_pagador", "mau_pagador")
    assert corpo["cliente_nome_abreviado"] == "Maria S."
    assert corpo["versao_modelo"] == "1.0.0"


def test_nome_completo_do_cliente_nao_e_armazenado_nem_devolvido(cliente_http, analise_valida):
    corpo = cliente_http.post(URL, json=analise_valida).get_json()
    assert "Silva" not in str(corpo)
    assert "nome_cliente" not in corpo["dados_cliente"]


@pytest.mark.parametrize(
    ("campo", "valor_invalido"),
    [
        ("idade", 15),
        ("taxa_parcela", 9),
        ("finalidade", "cassino"),
        ("nome_cliente", "<script>alert(1)</script>"),
    ],
)
def test_entrada_invalida_e_rejeitada(cliente_http, analise_valida, campo, valor_invalido):
    analise_valida[campo] = valor_invalido
    assert cliente_http.post(URL, json=analise_valida).status_code == 422


def test_erro_de_validacao_nao_devolve_os_dados_enviados(cliente_http, analise_valida):
    analise_valida["idade"] = 15
    corpo = cliente_http.post(URL, json=analise_valida).get_json()

    assert corpo["mensagem"] == "Dados inválidos"
    assert corpo["erros"][0]["campo"] == "idade"
    assert "Maria" not in str(corpo)


def test_campo_desconhecido_e_rejeitado(cliente_http, analise_valida):
    analise_valida["sexo_estado_civil"] = "masculino_solteiro"
    assert cliente_http.post(URL, json=analise_valida).status_code == 422


def test_listar_buscar_e_remover(cliente_http, analise_valida):
    criada = cliente_http.post(URL, json=analise_valida).get_json()

    lista = cliente_http.get(URL).get_json()
    assert lista["total"] == 1

    assert cliente_http.get(f"{URL}/{criada['id']}").status_code == 200
    assert cliente_http.delete(f"{URL}/{criada['id']}").status_code == 204
    assert cliente_http.get(f"{URL}/{criada['id']}").status_code == 404


def test_remover_inexistente_retorna_404_com_mensagem(cliente_http):
    resposta = cliente_http.delete(f"{URL}/999")
    assert resposta.status_code == 404
    assert resposta.get_json()["mensagem"] == "Análise 999 não encontrada"


def test_rota_do_modelo_informa_algoritmo_e_metricas(cliente_http):
    corpo = cliente_http.get("/api/v1/modelo").get_json()
    assert corpo["algoritmo"] == "SVM"
    assert corpo["metricas_teste"]["recall_mau_pagador"] >= 0.70
