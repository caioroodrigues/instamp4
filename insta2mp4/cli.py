"""Uso: python cli.py LINK [-o pasta] [--cookies cookies.txt]"""
import argparse
import sys

from downloader import DownloadError, baixar


def main():
    p = argparse.ArgumentParser(description="Instagram → MP4")
    p.add_argument("url")
    p.add_argument("-o", "--saida", default="downloads", help="pasta de saída")
    p.add_argument("--cookies", help="arquivo cookies.txt (conteúdo que exige login)")
    a = p.parse_args()
    try:
        print("Baixando…")
        print("Salvo em:", baixar(a.url, a.saida, a.cookies))
    except DownloadError as e:
        print("Erro:", e, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
