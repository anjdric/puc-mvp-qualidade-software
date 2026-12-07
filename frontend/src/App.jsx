/**
 * Componente raiz: monta a página e liga os hooks aos componentes de apresentação.
 * Nenhum componente abaixo daqui chama a API diretamente.
 */
import { useCallback, useState } from "react";

import { AvisoFlutuante } from "./components/AvisoFlutuante";
import { Cabecalho } from "./components/Cabecalho";
import { FormularioAnalise } from "./components/FormularioAnalise";
import { GeradorPerfil } from "./components/GeradorPerfil";
import { HistoricoAnalises } from "./components/HistoricoAnalises";
import { ModalResultado } from "./components/ModalResultado";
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
  const [perfil, setPerfil] = useState({ id: 0, dados: null });
  const [modalAberto, setModalAberto] = useState(false);

  // Cada perfil gerado ganha um id novo, que vira a `key` do formulário.
  const usarPerfil = (dados) => setPerfil((atual) => ({ id: atual.id + 1, dados }));
  const fecharModal = useCallback(() => setModalAberto(false), []);

  async function analisarEMostrar(dados) {
    const resultado = await analisar(dados);
    if (resultado.sucesso) {
      setModalAberto(true);
    }
    return resultado;
  }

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
        <GeradorPerfil aoGerar={usarPerfil} />
        <div className="conteudo__colunas">
          <FormularioAnalise
            key={perfil.id}
            perfil={perfil.dados}
            aoEnviar={analisarEMostrar}
            enviando={enviando}
          />
          <div className="conteudo__lateral">
            <ResultadoAnalise analise={ultimaAnalise} />
            <PainelModelo modelo={modelo} />
            <TabelaConversao conversao={conversao} />
          </div>
        </div>
        <HistoricoAnalises analises={analises} aoRemover={remover} />
      </main>
      <Rodape />
      {modalAberto && ultimaAnalise && (
        <ModalResultado analise={ultimaAnalise} aoFechar={fecharModal} />
      )}
    </>
  );
}
