/**
 * Definição dos campos do formulário de análise.
 *
 * O formulário é montado a partir desta lista: para mudar um campo, eu mudo
 * aqui e não no JSX. Os valores (`valor`) são exatamente o contrato da API;
 * os rótulos (`rotulo`) são o que o analista lê na tela, e `info` é a explicação
 * que aparece no ícone de informação ao lado de cada campo.
 */

export const CAMPOS_NUMERICOS = {
  duracao_meses: {
    rotulo: "Prazo (meses)",
    info: "Em quantos meses o cliente vai pagar o empréstimo. Prazos longos costumam elevar o risco.",
    min: 1,
    max: 120,
    padrao: 18,
  },
  valor_credito: {
    rotulo: "Valor do crédito (DM)",
    info: "Valor pedido, em DM (marcos alemães), a moeda da Alemanha quando o dataset foi coletado. Não é convertido para real: o modelo aprendeu com valores em DM.",
    min: 100,
    max: 100000,
    padrao: 2300,
    passo: 100,
  },
  taxa_parcela: {
    rotulo: "Peso da parcela na renda",
    info: "Quanto a parcela pesa na renda disponível do cliente, numa escala de 1 (parcela leve) a 4 (parcela pesada).",
    min: 1,
    max: 4,
    padrao: 3,
    ajuda: "1 = parcela leve, 4 = parcela pesada",
  },
  tempo_residencia: {
    rotulo: "Tempo na residência",
    info: "Há quanto tempo o cliente mora no endereço atual, numa escala de 1 (pouco tempo) a 4 (muito tempo). Estabilidade costuma reduzir o risco.",
    min: 1,
    max: 4,
    padrao: 3,
    ajuda: "1 = pouco tempo, 4 = muito tempo",
  },
  idade: {
    rotulo: "Idade",
    info: "Idade do cliente em anos. O modelo tende a dar mais alto risco a clientes jovens; esse viés está registrado na documentação.",
    min: 18,
    max: 100,
    padrao: 33,
  },
  qtd_creditos: {
    rotulo: "Créditos neste banco",
    info: "Quantos créditos o cliente tem neste banco, contando o que está sendo pedido agora.",
    min: 1,
    max: 10,
    padrao: 1,
    ajuda: "Contando este",
  },
  qtd_dependentes: {
    rotulo: "Dependentes",
    info: "Quantas pessoas dependem financeiramente do cliente.",
    min: 0,
    max: 10,
    padrao: 1,
  },
};

export const CAMPOS_SELECAO = {
  finalidade: {
    rotulo: "Finalidade",
    info: "Para que o dinheiro será usado.",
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
    info: 'Saldo da conta corrente do cliente neste banco, em DM (marcos alemães). "Não tem conta" significa que ele não tem conta corrente aqui.',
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
    info: "Quanto o cliente tem em poupança e aplicações, em DM (marcos alemães).",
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
    info: 'Como o cliente pagou créditos anteriores. "Conta crítica" indica créditos em outros bancos ou problemas graves de pagamento.',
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
    info: "Se o cliente já paga outros parcelamentos, em bancos ou em lojas.",
    padrao: "nenhum",
    opcoes: { nenhum: "Nenhum", banco: "Em banco", lojas: "Em lojas" },
  },
  outros_devedores: {
    rotulo: "Garantias",
    info: "Se há outra pessoa que garante a dívida: um co-solicitante (divide o empréstimo) ou um fiador (paga se o cliente não pagar).",
    padrao: "nenhum",
    opcoes: { nenhum: "Nenhuma", co_solicitante: "Co-solicitante", fiador: "Fiador" },
  },
  patrimonio: {
    rotulo: "Principal patrimônio",
    info: "O bem mais valioso do cliente, que serve de garantia indireta.",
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
    info: "Há quanto tempo o cliente está no emprego atual.",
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
    info: "Nível de qualificação profissional do cliente.",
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
    info: "Se o cliente mora em imóvel próprio, alugado ou cedido (sem pagar aluguel).",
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

/** Aviso sobre a moeda: o dataset é alemão, dos anos 1990, e os valores estão em marcos alemães. */
export const AVISO_MOEDA =
  "Os valores em DM estão em marcos alemães, a moeda do dataset German Credit (Alemanha, anos 1990). " +
  "O modelo foi treinado nessa moeda, por isso os valores não são convertidos para real.";
