# Instagram → MP4

## Instalação
    pip install -r requirements.txt
    # recomendado: instalar o ffmpeg (para juntar vídeo + áudio)
    #   Windows: winget install ffmpeg   |  macOS: brew install ffmpeg  |  Linux: sudo apt install ffmpeg

## Uso
Interface web:  `python app.py`  → abra http://127.0.0.1:5000
Linha de comando:  `python cli.py "https://www.instagram.com/reel/XXXX/" -o downloads`

## Conteúdo que exige login
Exporte seus cookies do navegador (extensão "Get cookies.txt LOCALLY") e use:
    python cli.py LINK --cookies cookies.txt

## Manutenção
O Instagram muda com frequência. Se parar de funcionar: `pip install -U yt-dlp`

## Aviso
Use só para conteúdo seu ou com permissão. Não exponha o app.py na internet sem autenticação.

## Publicar no Railway
1. Suba esta pasta para um repositório no GitHub (privado).
2. Railway → New Project → Deploy from GitHub repo (ele detecta o Dockerfile).
3. Em Variables, crie `ACCESS_TOKEN` com uma senha longa e aleatória.
4. Em Settings → Networking, clique em Generate Domain.
5. Abra o domínio, digite o token na página e use.

Atalhos do iPhone: Obter Conteúdo da URL → POST em https://SEU-DOMINIO/api/baixar,
cabeçalho `X-Token: SEU_TOKEN`, corpo JSON com `url`.

Importante: o Instagram bloqueia muitos IPs de datacenter. Se der erro de login/bloqueio,
use `COOKIES_B64` (base64 do cookies.txt) ou rode em casa com Tailscale.
