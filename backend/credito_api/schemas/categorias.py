"""Valores aceitos em cada atributo categórico: o contrato de entrada do modelo.

Estes rótulos são os mesmos que o notebook usa ao traduzir os códigos da UCI.
Se o notebook mudar uma categoria e eu esquecer de mudar aqui, o teste
`tests/test_contrato_modelo.py` falha e me avisa antes de ir para produção.
"""

from typing import Literal

StatusConta = Literal["negativo", "ate_200", "acima_200", "sem_conta"]

HistoricoCredito = Literal[
    "sem_creditos_ou_todos_pagos", "pagos_neste_banco", "em_dia", "atrasos_passados", "conta_critica"
]

# A documentação da UCI prevê "férias" (A47), mas nenhum cliente da base tem esse valor.
# Como o modelo nunca viu essa categoria, eu não a aceito na API.
Finalidade = Literal[
    "carro_novo",
    "carro_usado",
    "moveis_equipamentos",
    "radio_tv",
    "eletrodomesticos",
    "reformas",
    "educacao",
    "requalificacao",
    "negocios",
    "outros",
]

Poupanca = Literal["ate_100", "100_a_500", "500_a_1000", "acima_1000", "desconhecida_ou_sem"]

TempoEmprego = Literal["desempregado", "menos_1_ano", "1_a_4_anos", "4_a_7_anos", "7_anos_ou_mais"]

OutrosDevedores = Literal["nenhum", "co_solicitante", "fiador"]

Patrimonio = Literal["imovel", "poupanca_seguro_vida", "carro_ou_outros", "sem_patrimonio"]

OutrosParcelamentos = Literal["banco", "lojas", "nenhum"]

Moradia = Literal["aluguel", "propria", "gratuita"]

Profissao = Literal["nao_qualificado_nao_residente", "nao_qualificado_residente", "qualificado", "alta_qualificacao"]
