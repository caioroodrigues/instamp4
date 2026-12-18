"""Local: python app.py → http://127.0.0.1:5000
Produção (Railway/Docker): gunicorn app:app

Variáveis de ambiente:
  ACCESS_TOKEN  senha exigida em /api/baixar (obrigatória ao publicar online)
  COOKIES_B64   (opcional) cookies.txt em base64, para conteúdo que exige login
"""
import base64
import hmac
import os
import shutil
import tempfile
from pathlib import Path

from flask import Flask, after_this_request, jsonify, request, send_file, send_from_directory

from downloader import DownloadError, baixar

app = Flask(__name__, static_folder="static")

ACCESS_TOKEN = os.environ.get("ACCESS_TOKEN", "")
COOKIES_FILE = None
if os.environ.get("COOKIES_B64"):
    COOKIES_FILE = os.path.join(tempfile.gettempdir(), "cookies.txt")
    with open(COOKIES_FILE, "wb") as f:
        f.write(base64.b64decode(os.environ["COOKIES_B64"]))


def token_ok() -> bool:
    if not ACCESS_TOKEN:  # sem token configurado = uso local
        return True
    enviado = request.headers.get("X-Token", "")
    return hmac.compare_digest(enviado.encode(), ACCESS_TOKEN.encode())


@app.get("/")
def index():
    return send_from_directory("static", "index.html")


@app.get("/health")
def health():
    return "ok"


@app.post("/api/baixar")
def api_baixar():
    if not token_ok():
        return jsonify(erro="Token inválido ou ausente."), 401
    url = (request.get_json(silent=True) or {}).get("url", "")
    try:
        arquivo = baixar(url, cookies=COOKIES_FILE)
    except DownloadError as e:
        return jsonify(erro=str(e)), 400

    @after_this_request
    def limpar(resp):
        shutil.rmtree(Path(arquivo).parent, ignore_errors=True)
        return resp

    return send_file(arquivo, mimetype="video/mp4", as_attachment=True,
                     download_name=Path(arquivo).name)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
