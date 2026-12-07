/**
 * Componente raiz: monta a página e liga os hooks aos componentes de apresentação.
 * Nenhum componente abaixo daqui chama a API diretamente.
 */
import { Cabecalho } from "./components/Cabecalho";
import { FormularioAnalise } from "./components/FormularioAnalise";
import { HistoricoAnalises } from "./components/HistoricoAnalises";
import { MensagemErro } from "./components/MensagemErro";
import { PainelModelo } from "./components/PainelModelo";
import { ResultadoAnalise } from "./components/ResultadoAnalise";
import { useAnalises } from "./hooks/useAnalises";
import { useModelo } from "./hooks/useModelo";

export default function App() {
  const { analises, ultimaAnalise, enviando, erro, analisar, remover } = useAnalises();
  const modelo = useModelo();

  return (
    <>
      <Cabecalho />
      <main className="conteudo">
        <MensagemErro mensagem={erro} />
        <div className="conteudo__colunas">
          <FormularioAnalise aoEnviar={analisar} enviando={enviando} />
          <div className="conteudo__lateral">
            <ResultadoAnalise analise={ultimaAnalise} />
            <PainelModelo modelo={modelo} />
          </div>
        </div>
        <HistoricoAnalises analises={analises} aoRemover={remover} />
      </main>
    </>
  );
}
