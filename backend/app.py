"""Ponto de entrada da API.

Rodo com `flask run` (o Flask encontra este arquivo sozinho) ou com `python app.py`.
"""

from dotenv import load_dotenv

# Carrego o .env antes de criar a aplicação, porque a configuração lê as variáveis na importação.
load_dotenv()

from credito_api import create_app  # noqa: E402

app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
