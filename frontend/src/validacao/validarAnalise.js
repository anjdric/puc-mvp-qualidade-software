/**
 * Validação do formulário de análise no próprio navegador.
 *
 * As regras são as mesmas do schema da API (AnaliseEntrada). Valido aqui para
 * mostrar todas as pendências de uma vez, com o nome do campo que o analista lê
 * na tela, antes de gastar uma chamada. A API continua validando tudo: esta
 * camada é só para a experiência de uso, não para segurança.
 */
import { CAMPOS_NUMERICOS, CAMPOS_SELECAO } from "../constants/camposCliente";

// Mesma regra do back-end: só letras (com acento), separadas por espaço, hífen ou apóstrofo.
// O campo é o nome de uma pessoa; dele saem o nome abreviado e o pseudônimo gravados na análise.
const PADRAO_NOME = /^\p{L}+(?:[ '-]\p{L}+)*$/u;

export const MENSAGEM_NOME = "Use só letras, sem números ou símbolos (ex.: Maria da Silva).";

export function rotuloDoCampo(nome) {
  if (nome === "nome_cliente") {
    return "Nome do cliente";
  }
  return CAMPOS_NUMERICOS[nome]?.rotulo ?? CAMPOS_SELECAO[nome]?.rotulo ?? nome;
}

/** Devolvo a mensagem de erro do campo, ou null se o valor estiver ok. */
export function validarCampo(nome, valor) {
  if (nome === "nome_cliente") {
    const nomeLimpo = (valor ?? "").trim();
    if (nomeLimpo.length < 2) {
      return "Informe o nome do cliente, com pelo menos 2 letras.";
    }
    return PADRAO_NOME.test(nomeLimpo) ? null : MENSAGEM_NOME;
  }

  if (nome in CAMPOS_NUMERICOS) {
    const { min, max } = CAMPOS_NUMERICOS[nome];
    if (typeof valor !== "number" || Number.isNaN(valor)) {
      return "Informe um número.";
    }
    if (valor < min || valor > max) {
      return `Use um valor entre ${min.toLocaleString("pt-BR")} e ${max.toLocaleString("pt-BR")}.`;
    }
  }
  return null;
}

/** Valido o formulário inteiro e devolvo {campo: mensagem} só com os campos com problema. */
export function validarFormulario(valores) {
  const erros = {};
  for (const [nome, valor] of Object.entries(valores)) {
    const mensagem = validarCampo(nome, valor);
    if (mensagem) {
      erros[nome] = mensagem;
    }
  }
  return erros;
}

/**
 * Converto a lista de erros da API (422) para o mesmo formato {campo: mensagem}.
 * A mensagem da API vem em inglês (pydantic); por isso uso a minha regra do campo
 * e só caio na mensagem original se o campo não tiver regra aqui.
 */
export function errosDaApi(detalhes, valores) {
  const erros = {};
  for (const { campo, mensagem } of detalhes) {
    const nome = campo.split(".").at(-1);
    erros[nome] = validarCampo(nome, valores[nome]) ?? mensagem;
  }
  return erros;
}

/** Levo o analista até o campo: rolo a página com o campo no centro e coloco o foco nele. */
export function irParaCampo(nome) {
  const elemento = document.getElementById(`campo-${nome}`);
  if (!elemento) {
    return;
  }
  elemento.scrollIntoView({ behavior: "smooth", block: "center" });
  elemento.focus({ preventScroll: true });
}
