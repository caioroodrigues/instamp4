"""Núcleo: baixa um vídeo público de uma URL e entrega um arquivo .mp4."""
import re
import shutil
import tempfile
from pathlib import Path

import yt_dlp

URL_RE = re.compile(
    r"^https?://(www\.)?instagram\.com/(p|reel|reels|tv)/[\w\-]+", re.IGNORECASE
)


class DownloadError(Exception):
    pass


def validar_url(url: str) -> str:
    url = (url or "").strip()
    if not URL_RE.match(url):
        raise DownloadError(
            "Link inválido. Use o link de um post, reel ou IGTV "
            "(ex.: https://www.instagram.com/reel/XXXX/)."
        )
    return url


def baixar(url: str, destino: Path | None = None, cookies: str | None = None) -> Path:
    """Baixa o vídeo e devolve o caminho do .mp4.

    destino: pasta de saída (padrão: pasta temporária).
    cookies: caminho de um cookies.txt (necessário para conteúdo que exige login).
    """
    url = validar_url(url)
    destino = Path(destino) if destino else Path(tempfile.mkdtemp(prefix="insta_"))
    destino.mkdir(parents=True, exist_ok=True)

    opts = {
        "outtmpl": str(destino / "%(uploader)s_%(id)s.%(ext)s"),
        # prefere mp4 já pronto; senão junta vídeo+áudio (precisa do ffmpeg)
        "format": "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/bv*+ba/b",
        "merge_output_format": "mp4",
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
    }
    if cookies:
        opts["cookiefile"] = cookies
    if shutil.which("ffmpeg") is None:
        # sem ffmpeg, só aceita arquivos que já vêm com áudio+vídeo
        opts["format"] = "b[ext=mp4]/b"

    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=True)
            arquivo = Path(ydl.prepare_filename(info)).with_suffix(".mp4")
    except yt_dlp.utils.DownloadError as e:
        raise DownloadError(
            "Não foi possível baixar. O post pode ser privado, ter sido removido, "
            "ou exigir login (tente passar um cookies.txt).\n"
            f"Detalhe: {str(e).splitlines()[-1]}"
        ) from e

    if not arquivo.exists():
        raise DownloadError("O download terminou, mas o arquivo .mp4 não foi encontrado.")
    return arquivo
