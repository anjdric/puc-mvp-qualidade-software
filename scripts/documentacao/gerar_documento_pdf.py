"""Gero o PDF de entrega do documento de arquitetura a partir do Markdown.

Converto o Markdown em HTML com a biblioteca markdown, aplico o CSS de
impressão do meu padrão de documentos (A4, títulos em azul-marinho, tabelas
zebradas) e imprimo com o Chrome ou o Edge instalados, via Playwright, que é o
que me permite colocar o rodapé "Página X de Y".

O PDF é versionado pelo nome e nunca sobrescrito: para uma nova versão, passo
--versao e atualizo a tabela "Controle do documento".

Uso:
    pip install -r scripts/documentacao/requirements.txt
    python scripts/documentacao/gerar_documento_pdf.py [--versao 1.0] [--chrome CAMINHO]
"""

import argparse
import sys
from pathlib import Path

import markdown
from playwright.sync_api import sync_playwright

from gerar_diagramas import localizar_chrome

RAIZ = Path(__file__).resolve().parents[2]
ORIGEM = RAIZ / "docs" / "architecture" / "documento-arquitetura.md"
DESTINO = RAIZ / "docs" / "architecture" / "entrega"
PRODUTO = "MVP-Analise-Credito"

CSS = """
body { font: 9.6pt/1.45 "Segoe UI", "DejaVu Sans", Arial, sans-serif; color: #1f2a3a; }
h1 { color: #0b2545; font-size: 20pt; border-bottom: 3px solid #1f6fb2; padding-bottom: 6px; margin-top: 0; }
h2 { color: #0b2545; font-size: 14pt; break-before: page; border-left: 5px solid #1f6fb2; padding-left: 8px; }
h3 { color: #1f6fb2; font-size: 11pt; margin-top: 16px; }
h3, h4 { break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 12px; break-inside: avoid; }
th { background: #0b2545; color: #fff; text-align: left; padding: 5px 7px; font-weight: 600; }
td { border-bottom: 1px solid #cfe0f2; padding: 4px 7px; vertical-align: top; }
tr:nth-child(even) td { background: #f4f8fb; }
code { background: #eef5fc; padding: 1px 4px; border-radius: 3px; font-size: 8.8pt; }
pre { background: #eef5fc; padding: 8px; border-radius: 6px; }
blockquote { border-left: 4px solid #d9622b; background: #fdf3ee; margin: 10px 0; padding: 6px 12px; }
img { max-width: 100%; border: 1px solid #cfe0f2; border-radius: 6px; margin: 6px 0; break-inside: avoid; }
a { color: #1f6fb2; text-decoration: none; }
td:first-child a { white-space: nowrap; }
hr { border: 0; border-top: 1px solid #cfe0f2; }
"""

RODAPE = (
    '<div style="width:100%;font:7.5pt Segoe UI,Arial;color:#5b6878;padding:0 14mm;'
    'display:flex;justify-content:space-between">'
    "<span>{titulo}</span>"
    '<span>Página <span class="pageNumber"></span> de <span class="totalPages"></span></span></div>'
)


def montar_html(texto: str) -> tuple[str, str]:
    """Devolvo o título do documento e o HTML completo pronto para imprimir."""
    titulo = texto.splitlines()[0].lstrip("# ").strip()
    corpo = markdown.markdown(texto, extensions=["tables", "fenced_code", "sane_lists"])
    html = f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>{titulo}</title>'
    html += f"<style>{CSS}</style></head><body>{corpo}</body></html>"
    return titulo, html


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--versao", default="1.0", help="versão do documento (padrão 1.0)")
    parser.add_argument("--chrome", help="caminho do Chrome ou Edge")
    args = parser.parse_args()
    chrome = localizar_chrome(args.chrome)

    DESTINO.mkdir(parents=True, exist_ok=True)
    pdf = DESTINO / f"{PRODUTO}-Documento-de-Arquitetura-v{args.versao}.pdf"
    if pdf.exists():
        sys.exit(f"{pdf.name} já existe. Gere uma nova versão com --versao.")

    titulo, html = montar_html(ORIGEM.read_text(encoding="utf-8"))
    # Gravo o HTML ao lado do Markdown para os caminhos relativos das imagens continuarem valendo.
    temporario = ORIGEM.with_name("_impressao.html")
    temporario.write_text(html, encoding="utf-8")
    try:
        with sync_playwright() as playwright:
            navegador = playwright.chromium.launch(executable_path=chrome, args=["--no-sandbox"])
            pagina = navegador.new_page()
            pagina.goto(temporario.as_uri(), wait_until="networkidle")
            pagina.pdf(
                path=str(pdf),
                format="A4",
                margin={"top": "16mm", "right": "14mm", "bottom": "18mm", "left": "14mm"},
                display_header_footer=True,
                header_template="<span></span>",
                footer_template=RODAPE.format(titulo=titulo),
                print_background=True,
            )
            navegador.close()
    finally:
        temporario.unlink(missing_ok=True)
    print(f"PDF gerado: {pdf.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
