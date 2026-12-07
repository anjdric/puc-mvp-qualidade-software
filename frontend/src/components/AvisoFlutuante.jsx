/**
 * Aviso flutuante (toast), fixo no canto da tela.
 *
 * O aviso antigo ficava no topo da página e quem estava rolado para baixo não via.
 * Este fica preso à janela, aparece onde o analista estiver e só some quando ele
 * fecha ou quando o problema é resolvido. Renderizo dentro de #avisos (index.html),
 * para os avisos da página e do formulário empilharem sem se sobrepor.
 */
import { createPortal } from "react-dom";

export function AvisoFlutuante({ titulo, children, aoFechar }) {
  const destino = document.getElementById("avisos");
  if (!destino) {
    return null;
  }

  return createPortal(
    <div className="aviso" role="alert">
      <div className="aviso__cabecalho">
        <strong className="aviso__titulo">{titulo}</strong>
        <button
          type="button"
          className="aviso__fechar"
          onClick={aoFechar}
          aria-label="Fechar aviso"
        >
          ×
        </button>
      </div>
      <div className="aviso__corpo">{children}</div>
    </div>,
    destino,
  );
}
