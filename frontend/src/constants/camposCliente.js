/**
 * Definição dos campos do formulário de análise.
 *
 * O formulário é montado a partir desta lista: para mudar um campo, eu mudo
 * aqui e não no JSX. Os valores (`valor`) são exatamente o contrato da API;
 * os rótulos (`rotulo`) são o que o analista lê na tela.
 */

export const CAMPOS_NUMERICOS = {
  duracao_meses: { rotulo: "Prazo (meses)", min: 1, max: 120, padrao: 18 },
  valor_credito: {
    rotulo: "Valor do crédito (DM)",
    min: 100,
    max: 100000,
    padrao: 2300,
    passo: 100,
  },
  taxa_parcela: {
    rotulo: "Peso da parcela na renda",
    min: 1,
    max: 4,
    padrao: 3,
    ajuda: "1 = parcela leve, 4 = parcela pesada",
  },
  tempo_residencia: {
    rotulo: "Tempo na residência",
    min: 1,
    max: 4,
    padrao: 3,
    ajuda: "1 = pouco tempo, 4 = muito tempo",
  },
  idade: { rotulo: "Idade", min: 18, max: 100, padrao: 33 },
  qtd_creditos: {
    rotulo: "Créditos neste banco",
    min: 1,
    max: 10,
    padrao: 1,
    ajuda: "Contando este",
  },
  qtd_dependentes: { rotulo: "Dependentes", min: 0, max: 10, padrao: 1 },
};

export const CAMPOS_SELECAO = {
  finalidade: {
    rotulo: "Finalidade",
    padrao: "radio_tv",
    opcoes: {
      carro_novo: "Carro novo",
      carro_usado: "Carro usado",
      moveis_equipamentos: "Móveis e equipamentos",
      radio_tv: "Rádio e TV",
      eletrodomesticos: "Eletrodomésticos",
      reformas: "Reformas",
      educacao: "Educação",
      requalificacao: "Requalificação profissional",
      negocios: "Negócios",
      outros: "Outros",
    },
  },
  status_conta: {
    rotulo: "Saldo em conta corrente",
    padrao: "sem_conta",
    opcoes: {
      negativo: "Negativo",
      ate_200: "Até 200 DM",
      acima_200: "Acima de 200 DM",
      sem_conta: "Não tem conta",
    },
  },
  poupanca: {
    rotulo: "Poupança e aplicações",
    padrao: "ate_100",
    opcoes: {
      ate_100: "Até 100 DM",
      "100_a_500": "De 100 a 500 DM",
      "500_a_1000": "De 500 a 1.000 DM",
      acima_1000: "Acima de 1.000 DM",
      desconhecida_ou_sem: "Não tem ou não informado",
    },
  },
  historico_credito: {
    rotulo: "Histórico de crédito",
    padrao: "em_dia",
    opcoes: {
      sem_creditos_ou_todos_pagos: "Sem créditos ou todos pagos",
      pagos_neste_banco: "Todos pagos neste banco",
      em_dia: "Créditos em dia",
      atrasos_passados: "Teve atrasos no passado",
      conta_critica: "Conta crítica",
    },
  },
  outros_parcelamentos: {
    rotulo: "Outros parcelamentos",
    padrao: "nenhum",
    opcoes: { nenhum: "Nenhum", banco: "Em banco", lojas: "Em lojas" },
  },
  outros_devedores: {
    rotulo: "Garantias",
    padrao: "nenhum",
    opcoes: { nenhum: "Nenhuma", co_solicitante: "Co-solicitante", fiador: "Fiador" },
  },
  patrimonio: {
    rotulo: "Principal patrimônio",
    padrao: "carro_ou_outros",
    opcoes: {
      imovel: "Imóvel",
      poupanca_seguro_vida: "Poupança ou seguro de vida",
      carro_ou_outros: "Carro ou outros bens",
      sem_patrimonio: "Sem patrimônio",
    },
  },
  tempo_emprego: {
    rotulo: "Tempo no emprego atual",
    padrao: "1_a_4_anos",
    opcoes: {
      desempregado: "Desempregado",
      menos_1_ano: "Menos de 1 ano",
      "1_a_4_anos": "De 1 a 4 anos",
      "4_a_7_anos": "De 4 a 7 anos",
      "7_anos_ou_mais": "7 anos ou mais",
    },
  },
  profissao: {
    rotulo: "Qualificação profissional",
    padrao: "qualificado",
    opcoes: {
      nao_qualificado_nao_residente: "Não qualificado (não residente)",
      nao_qualificado_residente: "Não qualificado",
      qualificado: "Qualificado",
      alta_qualificacao: "Alta qualificação ou gestão",
    },
  },
  moradia: {
    rotulo: "Moradia",
    padrao: "propria",
    opcoes: { propria: "Própria", aluguel: "Aluguel", gratuita: "Cedida" },
  },
};

/** Agrupo os campos em seções, na ordem em que o analista costuma preencher. */
export const SECOES_FORMULARIO = [
  {
    titulo: "Empréstimo",
    campos: ["finalidade", "valor_credito", "duracao_meses", "taxa_parcela"],
  },
  {
    titulo: "Situação financeira",
    campos: [
      "status_conta",
      "poupanca",
      "historico_credito",
      "qtd_creditos",
      "outros_parcelamentos",
      "outros_devedores",
      "patrimonio",
    ],
  },
  {
    titulo: "Perfil do cliente",
    campos: [
      "idade",
      "tempo_emprego",
      "profissao",
      "moradia",
      "tempo_residencia",
      "qtd_dependentes",
    ],
  },
];

/**
 * Monto o estado inicial do formulário com os valores padrão de cada campo.
 * Escolhi como padrão o perfil mais comum da base (moda nas seleções e mediana nos números), para o analista mudar só o que difere.
 */
export function valoresIniciais() {
  const numericos = Object.fromEntries(
    Object.entries(CAMPOS_NUMERICOS).map(([nome, campo]) => [nome, campo.padrao]),
  );
  const selecoes = Object.fromEntries(
    Object.entries(CAMPOS_SELECAO).map(([nome, campo]) => [nome, campo.padrao]),
  );
  return { nome_cliente: "", ...numericos, ...selecoes };
}

export const ROTULOS_RESULTADO = {
  bom_pagador: {
    titulo: "Baixo risco",
    descricao: "O modelo classifica o cliente como bom pagador.",
  },
  mau_pagador: {
    titulo: "Alto risco",
    descricao: "O modelo classifica o cliente como mau pagador.",
  },
};
