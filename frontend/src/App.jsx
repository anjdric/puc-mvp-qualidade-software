/**
 * Componente raiz: monta a página e liga os hooks aos componentes de apresentação.
 * Nenhum componente abaixo daqui chama a API diretamente.
 */
import { AvisoFlutuante } from "./components/AvisoFlutuante";
import { Cabecalho } from "./components/Cabecalho";
import { FormularioAnalise } from "./components/FormularioAnalise";
import { HistoricoAnalises } from "./components/HistoricoAnalises";
import { PainelModelo } from "./components/PainelModelo";
import { ResultadoAnalise } from "./components/ResultadoAnalise";
import { Rodape } from "./components/Rodape";
import { SobreDataset } from "./components/SobreDataset";
import { TabelaConversao } from "./components/TabelaConversao";
import { useAnalises } from "./hooks/useAnalises";
import { useConversaoDm } from "./hooks/useConversaoDm";
import { useModelo } from "./hooks/useModelo";

export default function App() {
  const { analises, ultimaAnalise, enviando, erro, analisar, remover, limparErro } = useAnalises();
  const modelo = useModelo();
  const conversao = useConversaoDm();

  return (
    <>
      <Cabecalho />
      <main className="conteudo">
        {erro && (
          <AvisoFlutuante titulo="Não foi possível concluir" aoFechar={limparErro}>
            <p>{erro.message}</p>
          </AvisoFlutuante>
        )}
        <SobreDataset />
        <div className="conteudo__colunas">
          <FormularioAnalise aoEnviar={analisar} enviando={enviando} />
          <div className="conteudo__lateral">
            <ResultadoAnalise analise={ultimaAnalise} />
            <PainelModelo modelo={modelo} />
            <TabelaConversao conversao={conversao} />
          </div>
        </div>
        <HistoricoAnalises analises={analises} aoRemover={remover} />
      </main>
      <Rodape />
    </>
  );
}
