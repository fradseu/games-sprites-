"""Geradores de sprites: pessoas, prédios, navios, bichos, ícones e mais, feitos por código.

    import games_sprites as gs
    gs.pessoa("ferreiro", "oficio").salvar("ferreiro.png")
"""
from ._motor import fechar, instalar
from .geradores import (ACOES, ESCALA, ESTILOS, OFICINAS, bicho, cerco, estatua, gerar, gerar_tudo, icone, listar,
                        medalha, moinho, natureza, navio, obra, oficina, opcoes_pessoa, pessoa, predio, relogio, retrato)
from .sprite import Sprite

__version__ = "1.0.0"
