"""Renderizo os diagramas HTML de scripts/documentacao/diagramas em PNG.

Desenho cada diagrama em HTML/CSS (fica versionado e fácil de ajustar) e uso o
Chrome em modo headless para tirar a foto no tamanho declarado na meta "tamanho".
As imagens vão para docs/architecture/imagens, que é de onde o documento de
arquitetura e o PDF as leem.

Uso:
    python scripts/documentacao/gerar_diagramas.py [--chrome CAMINHO]
"""

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
ORIGEM = Path(__file__).resolve().parent / "diagramas"
DESTINO = RAIZ / "docs" / "architecture" / "imagens"

# Procuro primeiro os nomes comuns no Linux e depois os caminhos padrão do Windows.
CANDIDATOS_CHROME = [
    "google-chrome",
    "chromium",
    "chromium-browser",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


def localizar_chrome(informado: str | None) -> str:
    """Devolvo o executável do navegador ou encerro com uma mensagem clara."""
    for candidato in [informado, *CANDIDATOS_CHROME]:
        if not candidato:
            continue
        caminho = shutil.which(candidato) or (candidato if Path(candidato).exists() else None)
        if caminho:
            return caminho
    sys.exit("Não encontrei Chrome nem Edge. Informe o caminho com --chrome.")


def ler_tamanho(html: Path) -> tuple[int, int]:
    """Leio a meta "tamanho" (LARGURAxALTURA) que cada diagrama declara."""
    achado = re.search(r'name="tamanho" content="(\d+)x(\d+)"', html.read_text(encoding="utf-8"))
    if not achado:
        sys.exit(f"{html.name} não declara a meta tamanho.")
    return int(achado.group(1)), int(achado.group(2))


def renderizar(chrome: str, html: Path) -> Path:
    largura, altura = ler_tamanho(html)
    saida = DESTINO / html.with_suffix(".png").name
    subprocess.run(
        [
            chrome,
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=2",
            f"--window-size={largura},{altura}",
            f"--screenshot={saida}",
            html.as_uri(),
        ],
        check=True,
        capture_output=True,
    )
    return saida


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--chrome", help="caminho do Chrome ou Edge")
    chrome = localizar_chrome(parser.parse_args().chrome)

    DESTINO.mkdir(parents=True, exist_ok=True)
    for html in sorted(ORIGEM.glob("[0-9][0-9]-*.html")):
        print(f"{html.name} -> {renderizar(chrome, html).relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
