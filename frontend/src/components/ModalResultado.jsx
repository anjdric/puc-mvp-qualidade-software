/**
 * Janela (modal) com o resultado da análise, centralizada sobre a tela escurecida.
 *
 * Fecha pelo botão, pela tecla Esc ou com um clique fora da janela. Ao abrir, o foco
 * vai para o botão de fechar; ao fechar, volta para onde estava (o botão "Analisar risco").
 */
import { useEffect, useRef } from "react";
import { createPortal } from "react-dom";

import { ROTULOS_RESULTADO } from "../constants/camposCliente";

const MENSAGENS = {
  bom_pagador: (nome) =>
    `${nome} tem perfil de bom pagador. O crédito pode seguir para a aprovação do analista.`,
  mau_pagador: (nome) =>
    `${nome} tem perfil de mau pagador. Recomenda-se rever as condições ou pedir garantias antes de aprovar.`,
};

export function ModalResultado({ analise, aoFechar }) {
  const botaoFechar = useRef(null);

  useEffect(() => {
    const focoAnterior = document.activeElement;
    botaoFechar.current?.focus();

    function teclado(evento) {
      if (evento.key === "Escape") {
        aoFechar();
      } else if (evento.key === "Tab") {
        // A janela só tem um elemento focável: mantenho o foco nele (foco preso no modal).
        evento.preventDefault();
        botaoFechar.current?.focus();
      }
    }

    document.addEventListener("keydown", teclado);
    document.body.classList.add("modal-aberto");
    return () => {
      document.removeEventListener("keydown", teclado);
      document.body.classList.remove("modal-aberto");
      focoAnterior?.focus?.();
    };
  }, [aoFechar]);

  const { titulo } = ROTULOS_RESULTADO[analise.rotulo];
  const primeiroNome = analise.cliente_nome_abreviado.split(" ")[0];
  const confianca = Math.round(analise.probabilidade * 100);
  const icone = analise.rotulo === "bom_pagador" ? "✓" : "!";

  return createPortal(
    <div className="modal" onClick={aoFechar}>
      <div
        className={`modal__janela modal__janela--${analise.rotulo}`}
        role="dialog"
        aria-modal="true"
        aria-labelledby="modal-titulo"
        aria-describedby="modal-mensagem"
        onClick={(evento) => evento.stopPropagation()}
      >
        <div className="modal__icone" aria-hidden="true">
          {icone}
        </div>
        <p className="modal__cliente">Cliente {analise.cliente_nome_abreviado}</p>
        <h2 id="modal-titulo" className="modal__titulo">
          {titulo}
        </h2>
        <p id="modal-mensagem" className="modal__mensagem">
          {MENSAGENS[analise.rotulo](primeiroNome)}
        </p>
        <div className="modal__confianca">
          <span>Confiança do modelo</span>
          <strong>{confianca}%</strong>
        </div>
        <progress max="100" value={confianca} aria-label="Confiança do modelo" />
        <p className="modal__aviso">
          A classificação apoia a decisão do analista, mas não a substitui.
        </p>
        <button ref={botaoFechar} type="button" className="botao modal__fechar" onClick={aoFechar}>
          Fechar
        </button>
      </div>
    </div>,
    document.body,
  );
}
