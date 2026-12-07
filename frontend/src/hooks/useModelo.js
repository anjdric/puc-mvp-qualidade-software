/** Hook que busca, uma vez, as informações do modelo em uso na API. */
import { useEffect, useState } from "react";

import { analiseService } from "../services/analiseService";

export function useModelo() {
  const [modelo, setModelo] = useState(null);

  useEffect(() => {
    analiseService
      .consultarModelo()
      .then(setModelo)
      // Se a API estiver fora, o hook de análises já mostra o erro; aqui eu só não exibo o painel.
      .catch(() => setModelo(null));
  }, []);

  return modelo;
}
