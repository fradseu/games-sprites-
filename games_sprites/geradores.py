"""As funções que geram cada tipo de sprite."""
import webbrowser
from pathlib import Path

from . import catalogo as cat
from ._motor import pede
from .sprite import Sprite

ESCALA = 34  # pixels por metro: a mesma de todos, para combinarem na mesma cena
ESTILOS = ("europa", "sahel", "guine", "congo")
_OFICIO = ("trabalhar", "mexer", "semear", "pedir", "beber", "tocar", "atacar")
ACOES = ("andar", "correr", "parado", "danca") + _OFICIO


def _dirs(d, n):
    l = list(range(d)) if isinstance(d, int) else list(d)
    if not l or any(not 0 <= x < n for x in l):
        raise ValueError(f"direcoes: use de 1 a {n}, ou uma lista com números de 0 a {n - 1}.")
    return [x * n // d for x in l] if isinstance(d, int) and n % d == 0 else l


def _escala(e):
    if not 4 <= e <= 400:
        raise ValueError("escala: use entre 4 e 400 pixels por metro.")
    return e


def _acha_as(fam, nome, estilo="europa"):
    if estilo not in ESTILOS:
        raise ValueError(f"estilo: use um destes: {', '.join(ESTILOS)}.")
    k = cat.acha(fam, nome)
    i = cat.familia(fam)[k]
    if estilo != "europa" and not i.get("africa"):
        raise ValueError(f"{i['nome']} não tem versão africana.")
    return k, i


def predio(nome, nivel=1, estilo="europa", direcoes=4, escala=ESCALA, neve=False, sombra=False, aparar=True):
    """Construção pronta. nivel vai de 1 a 5; estilo: europa, sahel, guine ou congo."""
    k, i = _acha_as("predios", nome, estilo)
    if nivel not in range(1, 6):
        raise ValueError("nivel: use de 1 a 5.")
    if nivel > 1 and not i["nivel"]:
        raise ValueError(f"{i['nome']} só tem o nível 1.")
    d = _dirs(direcoes, 4)
    r = pede(estilo, "o=>fPredio(o)", dict(k=i["chave"], S=_escala(escala), nivel=nivel, dirs=d, neve=int(neve), sombra=sombra))
    return Sprite._de(f"{k}_n{nivel}" if nivel > 1 else k, r, d, escala, aparar)


def obra(nome, estilo="europa", direcoes=4, escala=ESCALA, neve=False, sombra=False, aparar=True):
    """Construção subindo: quatro etapas da obra e o prédio pronto, um quadro para cada."""
    k, i = _acha_as("predios", nome, estilo)
    if not i["obra"]:
        raise ValueError(f"{i['nome']} não tem etapas de obra.")
    d = _dirs(direcoes, 4)
    r = pede(estilo, "o=>fObra(o)", dict(k=i["chave"], S=_escala(escala), dirs=d, neve=int(neve), sombra=sombra))
    return Sprite._de("obra_" + k, r, d, escala, aparar)


def moinho(estilo="europa", direcoes=4, escala=ESCALA, neve=False, sombra=False, aparar=True):
    """Moinho de vento com as pás girando, em oito quadros."""
    if estilo not in ESTILOS:
        raise ValueError(f"estilo: use um destes: {', '.join(ESTILOS)}.")
    d = _dirs(direcoes, 4)
    r = pede(estilo, "o=>fMoinho(o)", dict(k="moinho", S=_escala(escala), dirs=d, neve=int(neve), sombra=sombra))
    return Sprite._de("moinho_girando", r, d, escala, aparar)


def navio(nome, velas=True, direcoes=8, escala=ESCALA, neve=False, aparar=True):
    """Navio em oito direções. velas=False mostra o navio parado, de velas recolhidas."""
    k = cat.acha("navios", nome)
    i = cat.familia("navios")[k]
    d = _dirs(direcoes, 8)
    ch = i["chave"] if velas else i.get("parado")
    if not ch:
        raise ValueError(f"{i['nome']} não tem velas para recolher.")
    r = pede("europa", "o=>fPredio(o)", dict(k=ch, S=_escala(escala), nivel=1, dirs=d, neve=int(neve), sombra=False))
    return Sprite._de(k if velas else k + "_parado", r, d, escala, aparar)


def _solto(fam, nome, direcoes, escala, neve, sombra, aparar):
    k = cat.acha(fam, nome)
    i = cat.familia(fam)[k]
    if "grupo" in i:
        d = _dirs(direcoes, 4)
        r = pede("europa", "o=>fPeca(o)", dict(grupo=i["grupo"], k=i["chave"], r=i.get("r", 5.2), S=_escala(escala), dirs=d, sombra=sombra))
    else:
        d = _dirs(direcoes, 4)
        r = pede("europa", "o=>fPredio(o)", dict(k=i["chave"], S=_escala(escala), nivel=1, dirs=d, neve=int(neve), sombra=sombra))
    return Sprite._de(k, r, d, escala, aparar)


def natureza(nome, direcoes=1, escala=ESCALA, neve=False, sombra=False, aparar=True):
    """Árvores, lavouras em cada fase, cercas e cochos."""
    return _solto("natureza", nome, direcoes, escala, neve, sombra, aparar)


def estatua(nome, direcoes=4, escala=ESCALA, neve=False, sombra=False, aparar=True):
    """Estátua dourada no pedestal."""
    return _solto("estatuas", nome, direcoes, escala, neve, sombra, aparar)


def cerco(nome, direcoes=4, escala=ESCALA, sombra=False, aparar=True):
    """Acampamento e máquinas de guerra."""
    return _solto("cerco", nome, direcoes, escala, False, sombra, aparar)


def bicho(nome, direcoes=8, escala=ESCALA, sombra=False, aparar=True):
    """Animal (ou carroça) em oito direções. Nos animais de criação são cinco passos e, no último quadro, ele comendo."""
    k = cat.acha("bichos", nome)
    i = cat.familia("bichos")[k]
    d = _dirs(direcoes, 8)
    r = pede("europa", "o=>fTracao(o)" if i.get("tracao") else "o=>fBicho(o)", dict(k=i["chave"], S=_escala(escala), dirs=d, sombra=sombra))
    return Sprite._de(k, r, d, escala, aparar)


def icone(nome, tamanho=96):
    """Ícone de mercadoria, arma ou menu, num quadrado de `tamanho` pixels."""
    k = cat.acha("icones", nome)
    if not 16 <= tamanho <= 1024:
        raise ValueError("tamanho: use entre 16 e 1024 pixels.")
    r = pede("europa", "o=>fIcone(o)", dict(k=cat.familia("icones")[k]["chave"], lado=tamanho))
    return Sprite._de(k, r, [0], None, False)


_SEXO = {"h": "h", "homem": "h", "masculino": "h", "m": "m", "mulher": "m", "feminino": "m", "f": "m"}


def _figura(nome, sexo, variacao, cores, troca):
    """Procura no elenco e depois nos moldes. Devolve a chave, o pedido da figura e a linha do elenco."""
    b = cat.simples(nome)
    if sexo is not None and sexo not in _SEXO:
        raise ValueError("sexo: use 'homem' ou 'mulher'.")
    sx = _SEXO.get(sexo)
    op = cat.dados()["_figura"]
    for c, v in troca.items():
        if c not in op["opcoes"]:
            raise TypeError(f"{c!r} não existe. Dá para trocar: {', '.join(op['opcoes'])}.")
        if v not in op["opcoes"][c]:
            raise ValueError(f"{c}: use um destes: {', '.join(op['opcoes'][c])}.")
    for c in cores or {}:
        if c not in op["cores"]:
            raise ValueError(f"cores: dá para pintar: {', '.join(op['cores'])}.")
    ped = dict(troca=troca, cores=cores or {})
    for k, i in cat.familia("pessoas").items():
        ms, fs = cat.simples(i["nome"]), cat.simples(i.get("feminino", i["nome"]))
        if b not in (cat.simples(k), ms, fs):
            continue
        sx = sx or ("m" if b == fs != ms else "h")
        if sexo is None and not any(sx in v for v in i["figuras"]):
            sx = "m" if sx == "h" else "h"
        vs = [v for v in i["figuras"] if sx in v]
        if not vs:
            raise ValueError(f"{i['nome']} não tem essa versão.")
        if not 1 <= variacao <= len(vs):
            raise ValueError(f"variacao: {i['nome']} tem {len(vs)}.")
        v = vs[variacao - 1]
        return k, {**ped, "i": v[sx]}, v
    for m, fem in op["moldes"].items():
        if b in (cat.simples(m), cat.simples(fem)):
            return b.replace(" ", "_"), {**ped, "i": None, "molde": m, "sexo": sx or ("h" if b == cat.simples(m) else "m")}, {}
    cat.acha("pessoas", nome)  # dá o erro com sugestões


def pessoa(nome, acao="andar", sexo=None, quadros=8, direcoes=8, escala=ESCALA, variacao=1, cores=None, sombra=True, aparar=True, **troca):
    """Pessoa animada em oito direções.

    acao      andar, correr, parado, danca, oficio (o trabalho dela) ou uma de ACOES
    sombra    a sombra no chão já vem pintada; com sombra=False ela não aparece
    cores     {"roupa": "#7a1f2b", "chapeu": "#223344", ...}
    **troca   muda a figura: chapeu="palha", barba="cheia", arma="espada"... (veja opcoes_pessoa())
    """
    k, ped, v = _figura(nome, sexo, variacao, cores, troca)
    of = acao == "oficio"
    if of:
        acao = v.get("acao")
        if not acao:
            raise ValueError(f"{nome} não tem ofício: escolha uma ação de ACOES.")
    if acao not in ACOES:
        raise ValueError(f"acao: use oficio ou uma destas: {', '.join(ACOES)}.")
    if not 1 <= quadros <= 32:
        raise ValueError("quadros: use de 1 a 32.")
    arma = v.get("ferramenta", "nenhuma")
    if arma != "nenhuma" and "arma" not in troca and (acao in _OFICIO or v.get("leva") and acao != "danca"):
        # quem trabalha larga o cajado, e o arco aparece armado na hora do tiro
        ped["troca"] = {**troca, "arma": {"cajado": "nenhuma", "arco": "arcoT"}.get(arma, arma) if acao in _OFICIO else arma}
    d = _dirs(direcoes, 8)
    r = pede("pessoas", "([p,o])=>fPessoa({...o,fig:figura(p)})",
             [ped, dict(acao=acao, quadros=quadros, dirs=d, S=_escala(escala), larg=3.2, y=-.44, chao=int(sombra))])
    return Sprite._de(f"{k}_{acao}", r, d, escala, aparar)


def retrato(nome, sexo=None, tamanho=132, variacao=1, cores=None, olha="direita", **troca):
    """Rosto de perto, para fichas e diálogos."""
    k, ped, _ = _figura(nome, sexo, variacao, cores, troca)
    if not 32 <= tamanho <= 2048:
        raise ValueError("tamanho: use entre 32 e 2048 pixels.")
    r = pede("pessoas", "([p,o])=>fRetrato({...o,fig:figura(p)})", [ped, dict(lado=tamanho, vira=-1 if olha == "esquerda" else 1)])
    return Sprite._de("retrato_" + k, r, [0], None, False)


def opcoes_pessoa():
    """O que dá para trocar numa pessoa: {campo: {valor: descrição}}, mais as cores e os moldes."""
    f = cat.dados()["_figura"]
    return {**f["opcoes"], "cores": f["cores"], "moldes": list(f["moldes"])}


def _latao():
    try:
        from .interface import medalhas
    except ImportError as e:
        raise ImportError("Os medalhões e o relógio pedem numpy e scipy: pip install numpy scipy") from e
    return medalhas


def medalha(nome, tamanho=132):
    """Medalhão de latão para botões e menus."""
    k = cat.acha("interface", nome)
    if k == "relogio":
        return relogio()
    m = _latao()
    m.novo()
    desenha, cor = m.DESENHOS[k]
    desenha()
    im = m.fecha(cor, tamanho)
    return Sprite("medalha_" + k, [[im]], (im.width / 2, im.height), [0], None)


def relogio():
    """Relógio das estações: mostrador quente, mostrador frio e ponteiro."""
    f = _latao().folha_relogio()
    n = f.height
    return Sprite("relogio", [[f.crop((i * n, 0, i * n + n, n)) for i in range(3)]], (n / 2, n), [0], None)


OFICINAS = ("3d", "pixel", "cartoon")


def oficina(qual="3d", abrir=True):
    """Abre no navegador a oficina onde se monta a pessoa com o mouse: 3d, pixel ou cartoon."""
    if qual not in OFICINAS:
        raise ValueError(f"oficina: use uma destas: {', '.join(OFICINAS)}.")
    p = Path(__file__).with_name("oficinas") / f"{qual}.html"
    if abrir:
        webbrowser.open(p.as_uri())
    return p


def listar(familia=None):
    """Nomes de tudo: {familia: {chave: nome}}, ou só de uma família."""
    f = lambda n: {k: v["nome"] for k, v in cat.familia(n).items()}
    return f(familia) if familia else {n: f(n) for n in cat.dados() if n[0] != "_"}


_POR_FAMILIA = {"pessoas": pessoa, "predios": predio, "navios": navio, "bichos": bicho, "natureza": natureza,
                "estatuas": estatua, "cerco": cerco, "icones": icone, "interface": medalha}


def gerar(familia, nome, **op):
    """O mesmo que chamar a função da família: gerar('icones', 'peixe')."""
    cat.familia(familia)
    return _POR_FAMILIA[familia](nome, **op)


def gerar_tudo(familia, pasta, info=True, formato="webp", **op):
    """Gera a família inteira numa pasta. Pula o que já existe, então dá para parar e continuar."""
    pasta, feitos = Path(pasta), []
    for k in cat.familia(familia):
        p = pasta / f"{k.replace(' ', '_')}.{formato}"
        if not p.exists():
            gerar(familia, k, **op).salvar(p, info=info)
        feitos.append(p)
    return feitos
