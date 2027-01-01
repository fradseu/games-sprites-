import json

import pytest

import games_sprites as gs


def test_pessoa_folha_e_medidas(tmp_path):
    s = gs.pessoa("ferreiro", quadros=2, direcoes=[0, 4])
    w, h = s.tamanho
    assert s.imagem.size == (2 * w, 2 * h) and 0 < s.pe[0] < w and 0 < s.pe[1] <= h
    s.salvar(tmp_path / "f.webp", info=True)
    assert json.loads((tmp_path / "f.json").read_text("utf-8"))["colunas"] == 2


def test_nomes_com_acento_e_no_feminino():
    assert gs.pessoa("Açougueira", "parado", quadros=1, direcoes=1).nome == "acougueiro_parado"
    assert gs.pessoa("Lu", "parado", quadros=1, direcoes=1).nome == "lu_parado"


@pytest.mark.parametrize("estilo", gs.ESTILOS)
def test_predio_cresce_com_o_nivel(estilo):
    f = lambda n: gs.predio("casa", nivel=n, estilo=estilo, direcoes=1, escala=12).tamanho[1]
    assert f(4) > f(1)


def test_um_de_cada_familia():
    for familia, itens in gs.listar().items():
        op = {} if familia in ("icones", "interface", "pessoas") else {"escala": 12}
        assert gs.gerar(familia, next(iter(itens)), **op).imagem.getbbox(), familia


def test_erro_sugere_o_nome_certo():
    with pytest.raises(KeyError, match="ferreiro"):
        gs.pessoa("ferero")
    with pytest.raises(ValueError):
        gs.predio("forca", nivel=3)
