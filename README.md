# games-sprites

Geradores de sprites feitos por código. Não há imagem pronta aqui dentro: cada pessoa, prédio ou navio é um modelo 3D escrito em código, fotografado na hora, no tamanho, na direção e na pose que você pedir.

```python
import games_sprites as gs

gs.pessoa("ferreiro", "oficio").salvar("ferreiro.png")
```

## Instalar

```bash
pip install git+https://github.com/fradseu/games-sprites-.git
games-sprites instalar
```

O segundo comando baixa o navegador que desenha os sprites (Chromium) e só precisa uma vez. Se o computador já tem Chrome ou Edge, dá para pular: o pacote tenta usar o que existe.

Para mexer no código:

```bash
git clone https://github.com/fradseu/games-sprites-.git
cd games-sprites-
pip install -e .
```

## Usar

```python
gs.listar()                       # tudo o que existe
gs.listar("predios")              # só uma família

gs.pessoa("padeira")                                # andando, 8 direções × 8 quadros
gs.pessoa("arqueiro", "oficio", direcoes=[1])       # atirando, só uma direção
gs.pessoa("camponês", chapeu="palha", cores={"roupa": "#7a1f2b"})
gs.opcoes_pessoa()                                  # tudo o que dá para trocar
gs.retrato("capitã")                                # rosto, para fichas

gs.predio("casa", nivel=5)                          # níveis de 1 a 5
gs.predio("prefeitura", estilo="sahel")             # europa, sahel, guine, congo
gs.predio("forja", neve=True)
gs.obra("padaria")                                  # as etapas da construção
gs.moinho()                                         # pás girando

gs.navio("nau")
gs.navio("coca", velas=False)
gs.bicho("vaca")
gs.natureza("cerejeira")
gs.icone("peixe", tamanho=128)
gs.medalha("expedicao")
```

Os nomes valem com ou sem acento. Se você errar, a mensagem sugere o nome certo.

### O que volta

Toda função devolve um `Sprite`:

| | |
|---|---|
| `s.imagem` | a folha inteira (imagem do Pillow): uma linha por direção, uma coluna por quadro |
| `s.quadro(i, direcao)` | um quadro só |
| `s.pe` | ponto do quadro que encosta no chão, para posicionar no jogo |
| `s.salvar("x.png")` | também `.webp` e `.gif`; com `info=True` grava um `.json` com as medidas |
| `s.com_sombra()` | pinta a sombra embaixo (gere com `sombra=True`) |

`escala` é em pixels por metro. O padrão é 34 em tudo, então pessoa, casa e navio combinam na mesma cena.

Em pessoas, bichos e navios, a direção 0 olha para quem vê, a 2 para a direita, a 4 de costas e a 6 para a esquerda.

### Linha de comando

```bash
games-sprites listar icones
games-sprites gerar predios moinho nivel=3 neve=sim -o moinho.png
games-sprites tudo icones pasta_dos_icones
games-sprites oficina 3d        # monta a pessoa com o mouse; também pixel e cartoon
```

## Pastas

| Pasta | O que tem |
|---|---|
| `games_sprites/pessoas` | corpo, roupas, poses e o elenco |
| `games_sprites/predios` | construções, etapas da obra, níveis e os estilos africanos |
| `games_sprites/navios` | navios de guerra (os mercantes estão em `predios/02_casas.js`) |
| `games_sprites/bichos` | criação e animais de carga |
| `games_sprites/icones` | mercadorias e armas |
| `games_sprites/estatuas` | estátuas douradas |
| `games_sprites/cerco` | acampamento (as máquinas estão em `predios/10_quartel.js`) |
| `games_sprites/interface` | medalhões de latão e relógio |
| `games_sprites/oficinas` | três páginas de montar pessoas no navegador |
| `games_sprites/motor` | luz, sombra, materiais e câmera |

## Galeria

**Pessoas**
![Pessoas](docs/pessoas.webp)
**Prédios**
![Prédios](docs/predios.webp)
**Navios**
![Navios](docs/navios.webp)
**Bichos**
![Bichos](docs/bichos.webp)
**Natureza**
![Natureza](docs/natureza.webp)
**Estátuas**
![Estátuas](docs/estatuas.webp)
**Cerco**
![Cerco](docs/cerco.webp)
**Ícones**
![Ícones](docs/icones.webp)
**Interface**
![Interface](docs/interface.webp)
