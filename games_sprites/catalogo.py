"""Nomes de tudo o que dá para gerar, e a busca por nome."""
import difflib
import json
import unicodedata
from functools import lru_cache
from pathlib import Path

_ARQ = Path(__file__).with_name("catalogo.json")


def simples(t):
    """'Açougueiro com tábua' -> 'acougueiro com tabua'"""
    t = unicodedata.normalize("NFD", str(t)).encode("ascii", "ignore").decode().lower()
    return " ".join(t.replace("_", " ").replace("-", " ").split())


@lru_cache
def dados():
    return json.loads(_ARQ.read_text("utf-8"))


def familia(nome):
    d = dados()
    if nome not in d:
        raise KeyError(f"Família {nome!r} não existe. Use uma destas: {', '.join(d)}.")
    return d[nome]


def acha(fam, nome):
    """Chave do item, aceitando a chave curta ou o nome por extenso, com ou sem acento."""
    f, b = familia(fam), simples(nome)
    for k in f:
        if simples(k) == b:
            return k
    for k, v in f.items():
        if b in [simples(x) for x in v.get("nomes", [v["nome"]])]:
            return k
    op = {simples(k): k for k in f} | {simples(v["nome"]): k for k, v in f.items()}
    perto = [op[x] for x in difflib.get_close_matches(b, op, 4, .5)]
    dica = f" Você quis dizer: {', '.join(dict.fromkeys(perto))}?" if perto else ""
    raise KeyError(f"Não achei {nome!r} em {fam}.{dica} Veja todos com gs.listar({fam!r}).")
