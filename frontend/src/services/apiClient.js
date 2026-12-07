/**
 * Cliente HTTP da aplicação.
 *
 * Centralizo aqui o fetch, a URL base e o tratamento de erro. Os serviços só
 * dizem "GET em /analises" e recebem o JSON pronto, ou um ErroApi com uma
 * mensagem que dá para mostrar na tela.
 */

// A URL vem do .env.local (VITE_API_URL). Se não estiver definida, uso a do back-end local.
const URL_BASE = import.meta.env.VITE_API_URL ?? "http://localhost:5000/api/v1";

export class ErroApi extends Error {
  constructor(mensagem, status, detalhes = []) {
    super(mensagem);
    this.name = "ErroApi";
    this.status = status;
    this.detalhes = detalhes;
  }
}

/**
 * Traduzo a resposta de erro da API para uma mensagem legível.
 * A API sempre devolve {mensagem, erros}; nos erros de validação (422), `erros` lista os campos.
 */
async function criarErro(resposta) {
  const corpo = await resposta.json().catch(() => null);
  const campos = corpo?.erros?.map((erro) => erro.campo) ?? [];

  const mensagem = campos.length
    ? `Verifique os campos: ${campos.join(", ")}`
    : (corpo?.mensagem ?? `Erro ${resposta.status} ao chamar a API`);
  return new ErroApi(mensagem, resposta.status, corpo?.erros ?? []);
}

export async function requisitar(caminho, { metodo = "GET", corpo } = {}) {
  let resposta;
  try {
    resposta = await fetch(`${URL_BASE}${caminho}`, {
      method: metodo,
      headers: corpo ? { "Content-Type": "application/json" } : undefined,
      body: corpo ? JSON.stringify(corpo) : undefined,
    });
  } catch {
    throw new ErroApi("Não consegui falar com a API. Ela está rodando?", 0);
  }

  if (!resposta.ok) {
    throw await criarErro(resposta);
  }
  return resposta.status === 204 ? null : resposta.json();
}
