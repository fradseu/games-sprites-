"""O resultado de qualquer gerador: quadros do mesmo tamanho, organizados por direção."""
import base64
import io
import json
from pathlib import Path

from PIL import Image, ImageChops


def _abre(u):
    return Image.open(io.BytesIO(base64.b64decode(u.split(",")[1]))).convert("RGBA")


class Sprite:
    """Folha de sprites.

    quadros[d][i]  imagem da direção d, quadro i
    pe             (x, y) do ponto que encosta no chão, igual em todos os quadros
    sombras        mesma organização dos quadros, ou None
    """

    def __init__(self, nome, quadros, pe, direcoes, escala, sombras=None):
        self.nome, self.quadros, self.pe = nome, quadros, tuple(pe)
        self.direcoes, self.escala, self.sombras = list(direcoes), escala, sombras

    @classmethod
    def _de(cls, nome, r, direcoes, escala, aparar=True):
        ler = lambda g: [[_abre(u) for u in l] for l in g]
        s = cls(nome, ler(r["q"]), r["pe"], direcoes, escala, ler(r["s"]) if r.get("s") else None)
        return s.aparar() if aparar else s

    def aparar(self):
        """Corta a sobra transparente, igual em todos os quadros, e acerta o pé."""
        uniao = None
        for l in self.quadros + (self.sombras or []):
            for q in l:
                a = q.getchannel("A").point(lambda v: 255 if v > 5 else 0)
                uniao = a if uniao is None else ImageChops.lighter(uniao, a)
        b = uniao.getbbox()
        if not b:
            return self
        w, h = uniao.size
        b = (max(0, b[0] - 1), max(0, b[1] - 1), min(w, b[2] + 1), min(h, b[3] + 1))
        corta = lambda g: [[q.crop(b) for q in l] for l in g]
        self.quadros = corta(self.quadros)
        self.sombras = self.sombras and corta(self.sombras)
        self.pe = (round(self.pe[0] - b[0], 1), round(self.pe[1] - b[1], 1))
        return self

    @property
    def tamanho(self):
        """(largura, altura) de um quadro."""
        return self.quadros[0][0].size

    def _folha(self, g):
        w, h = self.tamanho
        f = Image.new("RGBA", (w * len(g[0]), h * len(g)))
        for j, l in enumerate(g):
            for i, q in enumerate(l):
                f.paste(q, (i * w, j * h))
        return f

    @property
    def imagem(self):
        """A folha inteira: uma linha por direção, uma coluna por quadro."""
        return self._folha(self.quadros)

    @property
    def sombra(self):
        """A folha das sombras, para pôr embaixo da outra."""
        return self.sombras and self._folha(self.sombras)

    def quadro(self, i=0, direcao=0):
        """Um quadro só. `direcao` é a posição na lista `direcoes`."""
        return self.quadros[direcao][i]

    def com_sombra(self):
        """Devolve outro sprite com a sombra já pintada embaixo."""
        if not self.sombras:
            raise ValueError("Este sprite foi gerado sem sombra: use sombra=True ao gerar.")
        g = [[Image.alpha_composite(s, q) for s, q in zip(ls, lq)] for ls, lq in zip(self.sombras, self.quadros)]
        return Sprite(self.nome, g, self.pe, self.direcoes, self.escala)

    @property
    def info(self):
        """Medidas que o jogo precisa para recortar e posicionar."""
        w, h = self.tamanho
        return {"nome": self.nome, "largura": w, "altura": h, "colunas": len(self.quadros[0]),
                "linhas": len(self.quadros), "direcoes": self.direcoes, "pe": list(self.pe),
                "pixels_por_metro": self.escala}

    def salvar(self, caminho, info=False, qualidade=90):
        """Salva em .png, .webp ou .gif. Com info=True, grava também um .json com as medidas."""
        p = Path(caminho)
        p.parent.mkdir(parents=True, exist_ok=True)
        if p.suffix.lower() == ".gif":
            return self.salvar_gif(p)
        op = {"quality": qualidade, "method": 6} if p.suffix.lower() == ".webp" else {}
        self.imagem.save(p, **op)
        if self.sombras:
            self.sombra.save(p.with_name(p.stem + "_sombra" + p.suffix), **op)
        if info:
            p.with_suffix(".json").write_text(json.dumps(self.info, ensure_ascii=False, indent=1), "utf-8")
        return p

    def salvar_gif(self, caminho, direcao=None, ms=110, fundo="#7d9a5c"):
        """Animação para ver o movimento. Sem `direcao`, passa por todas."""
        p = Path(caminho)
        p.parent.mkdir(parents=True, exist_ok=True)
        ls = self.quadros if direcao is None else [self.quadros[direcao]]
        t = []
        for l in ls:
            for q in l:
                f = Image.new("RGBA", q.size, fundo)
                f.alpha_composite(q)
                t.append(f.convert("RGB"))
        t[0].save(p, save_all=True, append_images=t[1:], duration=ms if len(ls[0]) > 1 else 400, loop=0)
        return p

    def _repr_png_(self):
        b = io.BytesIO()
        self.imagem.save(b, "PNG")
        return b.getvalue()

    def __repr__(self):
        w, h = self.tamanho
        return f"<Sprite {self.nome}: {len(self.quadros)} direção(ões) × {len(self.quadros[0])} quadro(s), {w}×{h} px>"
