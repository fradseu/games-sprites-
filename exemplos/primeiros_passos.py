"""Gera um pouco de cada coisa na pasta saida/."""
import games_sprites as gs

gs.pessoa("ferreiro", "oficio").salvar("saida/ferreiro.png", info=True)
gs.pessoa("camponês", chapeu="palha", barba="cheia", cores={"roupa": "#7a1f2b"}).salvar("saida/campones.gif")
gs.predio("moinho", nivel=3, sombra=True).com_sombra().salvar("saida/moinho.png")
gs.obra("padaria").salvar("saida/obra_padaria.png")
gs.navio("nau").salvar("saida/nau.webp")
gs.bicho("vaca").salvar("saida/vaca.gif")
gs.icone("peixe").salvar("saida/peixe.png")
gs.medalha("expedicao").salvar("saida/medalha.png")
