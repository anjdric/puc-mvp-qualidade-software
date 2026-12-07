/**
 * Hook que concentra o estado das análises: lista, carregamento, erro e as ações.
 *
 * Os componentes ficam só com a apresentação; toda a conversa com a API passa
 * por aqui. É o mesmo papel que o serviço tem no back-end.
 */
import { useEffect, useState } from "react";

import { analiseService } from "../services/analiseService";

export function useAnalises() {
  const [analises, setAnalises] = useState([]);
  const [ultimaAnalise, setUltimaAnalise] = useState(null);
  const [enviando, setEnviando] = useState(false);
  const [erro, setErro] = useState(null);

  // Carrego o histórico uma vez, quando a tela abre. A flag `ativo` evita
  // atualizar o estado se o componente sair da tela antes de a API responder.
  useEffect(() => {
    let ativo = true;
    analiseService
      .listar()
      .then((resposta) => ativo && setAnalises(resposta.analises))
      .catch((falha) => ativo && setErro(falha.message));
    return () => {
      ativo = false;
    };
  }, []);

  async function analisar(dados) {
    setEnviando(true);
    setErro(null);
    try {
      const analise = await analiseService.criar(dados);
      setUltimaAnalise(analise);
      setAnalises((atuais) => [analise, ...atuais]);
      return true;
    } catch (falha) {
      setErro(falha.message);
      return false;
    } finally {
      setEnviando(false);
    }
  }

  async function remover(id) {
    setErro(null);
    try {
      await analiseService.remover(id);
      setAnalises((atuais) => atuais.filter((analise) => analise.id !== id));
      setUltimaAnalise((atual) => (atual?.id === id ? null : atual));
    } catch (falha) {
      setErro(falha.message);
    }
  }

  return { analises, ultimaAnalise, enviando, erro, analisar, remover };
}
