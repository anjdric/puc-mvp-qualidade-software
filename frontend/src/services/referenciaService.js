/** Serviço dos dados de referência da tela, como a conversão de DM para real. */
import { requisitar } from "./apiClient";

export const referenciaService = {
  consultarConversaoDm: () => requisitar("/referencias/conversao-dm"),
};
