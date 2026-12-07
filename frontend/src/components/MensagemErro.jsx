/** Aviso de erro acessível: o leitor de tela anuncia assim que ele aparece. */
export function MensagemErro({ mensagem }) {
  if (!mensagem) {
    return null;
  }
  return (
    <div className="erro" role="alert">
      {mensagem}
    </div>
  );
}
