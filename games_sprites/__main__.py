"""Linha de comando: python -m games_sprites --ajuda"""
import argparse
import sys

from . import geradores as g
from ._motor import instalar


def _valor(t):
    k, _, v = t.partition("=")
    if not _:
        raise argparse.ArgumentTypeError(f"{t!r}: escreva assim: nivel=3")
    return k, {"sim": True, "nao": False, "não": False}.get(v, int(v) if v.isdigit() else v)


def main(a=None):
    p = argparse.ArgumentParser("games-sprites", description="Gera sprites por código.")
    s = p.add_subparsers(dest="c", required=True)
    q = s.add_parser("listar", help="mostra tudo o que dá para gerar")
    q.add_argument("familia", nargs="?")
    q = s.add_parser("gerar", help="gera um sprite: gerar predios moinho nivel=3 -o moinho.png")
    q.add_argument("familia")
    q.add_argument("nome")
    q.add_argument("opcoes", nargs="*", type=_valor)
    q.add_argument("-o", "--saida")
    q.add_argument("--info", action="store_true", help="grava também o .json com as medidas")
    q = s.add_parser("tudo", help="gera uma família inteira numa pasta")
    q.add_argument("familia")
    q.add_argument("pasta")
    q.add_argument("opcoes", nargs="*", type=_valor)
    q = s.add_parser("oficina", help="abre a oficina de montar pessoas no navegador")
    q.add_argument("qual", nargs="?", default="3d", choices=g.OFICINAS)
    s.add_parser("instalar", help="baixa o navegador que desenha os sprites")
    a = p.parse_args(a)
    try:
        if a.c == "listar":
            l = g.listar(a.familia)
            for f, i in ({a.familia: l} if a.familia else l).items():
                print(f"\n{f} ({len(i)})")
                for k, n in i.items():
                    print(f"  {k:<24}{n}")
        elif a.c == "gerar":
            r = g.gerar(a.familia, a.nome, **dict(a.opcoes))
            print(r, "->", r.salvar(a.saida or r.nome.replace(" ", "_") + ".png", info=a.info))
        elif a.c == "tudo":
            print(len(g.gerar_tudo(a.familia, a.pasta, **dict(a.opcoes))), "arquivos em", a.pasta)
        elif a.c == "oficina":
            print(g.oficina(a.qual))
        else:
            instalar()
    except (KeyError, ValueError, TypeError, ImportError) as e:
        sys.exit(str(e.args[0]))


if __name__ == "__main__":
    main()
