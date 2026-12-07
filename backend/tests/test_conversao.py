"""Testes da tabela de conversão de DM para real, servida a partir do SQLite."""

from decimal import Decimal

from credito_api.extensions import db
from credito_api.models.cotacao import Cotacao

URL = "/api/v1/referencias/conversao-dm"


def test_cotacao_inicial_e_gravada_no_banco(app):
    with app.app_context():
        assert db.session.query(Cotacao).count() == 1


def test_conversao_usa_a_taxa_fixa_do_euro(cliente_http):
    corpo = cliente_http.get(URL).get_json()

    assert Decimal(str(corpo["dm_por_euro"])) == Decimal("1.95583")
    real_por_dm = Decimal(str(corpo["euro_em_reais"])) / Decimal("1.95583")
    assert Decimal(str(corpo["real_por_dm"])) == real_por_dm.quantize(Decimal("0.0001"))


def test_valores_de_referencia_sao_convertidos(cliente_http):
    corpo = cliente_http.get(URL).get_json()
    real_por_dm = Decimal(str(corpo["euro_em_reais"])) / Decimal(str(corpo["dm_por_euro"]))

    for item in corpo["valores"]:
        esperado = (real_por_dm * item["marcos"]).quantize(Decimal("0.01"))
        assert Decimal(str(item["reais"])) == esperado
    assert corpo["fonte"] and corpo["data_referencia"]


def test_cotacao_mais_recente_e_a_usada(app, cliente_http):
    with app.app_context():
        db.session.add(
            Cotacao(
                dm_por_euro=Decimal("1.95583"),
                euro_em_reais=Decimal("7.0000"),
                data_referencia=Cotacao.query.first().data_referencia.replace(year=2027),
                fonte="teste",
            )
        )
        db.session.commit()

    assert cliente_http.get(URL).get_json()["fonte"] == "teste"
