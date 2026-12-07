/**
 * Serviço de análises: uma função por rota da API.
 *
 * Os componentes não conhecem URL nem método HTTP. Se a API mudar de versão,
 * só este arquivo e o apiClient mudam.
 */
import { requisitar } from "./apiClient";

export const analiseService = {
  criar: (dados) => requisitar("/analises", { metodo: "POST", corpo: dados }),
  listar: () => requisitar("/analises"),
  remover: (id) => requisitar(`/analises/${id}`, { metodo: "DELETE" }),
  consultarModelo: () => requisitar("/modelo"),
};
