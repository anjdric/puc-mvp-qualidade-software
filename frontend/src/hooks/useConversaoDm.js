/** Hook que busca, uma vez, a tabela de conversão de DM para real gravada no banco da API. */
import { useEffect, useState } from "react";

import { referenciaService } from "../services/referenciaService";

export function useConversaoDm() {
  const [conversao, setConversao] = useState(null);

  useEffect(() => {
    referenciaService
      .consultarConversaoDm()
      .then(setConversao)
      // Sem a API, só não mostro a tabela; o aviso de erro já aparece no topo da página.
      .catch(() => setConversao(null));
  }, []);

  return conversao;
}
