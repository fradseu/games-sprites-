"""Liga o navegador invisível que desenha os modelos e guarda uma página aberta por cenário."""
import atexit
import queue
import subprocess
import sys
import threading
from pathlib import Path

PASTA = Path(__file__).parent
_TROCA = 40  # depois de tantas fotos a página é refeita, para devolver a memória


def _predios():
    todos = sorted((PASTA / "predios").glob("[0-9]*.js"))
    corte = next(i for i, f in enumerate(todos) if f.name.startswith("05_"))
    return todos[:corte], todos[corte:-2], todos[-2:]


def _arquivos(cenario):
    p = lambda *l: [PASTA / x for x in l]
    if cenario == "pessoas":
        return "", p("pessoas/figura.js", "pessoas/elenco.js", "pessoas/fotografa.js")
    base, meio, niveis = _predios()
    estudio = p("motor/estudio.js")
    if cenario == "europa":
        extra = p("navios/guerra.js", "icones/icones.js", "bichos/tracao.js", "bichos/criacao.js",
                  "icones/mais_icones.js", "icones/armas.js", "estatuas/douradas.js", "cerco/acampamento.js")
        return "", base + p("estatuas/figuras.js") + meio + extra + estudio + niveis + p("motor/fotografa.js")
    letra = {"sahel": "S", "guine": "G", "congo": "C"}[cenario]
    extra = p("icones/icones.js", "bichos/tracao.js", "bichos/criacao.js", "icones/mais_icones.js",
              "icones/armas.js", "cerco/acampamento.js")
    return (f"window.EST='{letra}';",
            base + meio + extra + estudio + niveis[:1] + p("predios/africa/estilos.js", "predios/africa/ajustes.js")
            + niveis[1:] + p("motor/fotografa.js"))


def instalar():
    """Baixa o navegador que desenha os sprites (só precisa uma vez)."""
    subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"], check=True)


class _Motor(threading.Thread):
    """Tudo acontece nesta linha de execução, para funcionar também dentro do Jupyter."""

    def __init__(self):
        super().__init__(daemon=True, name="games-sprites")
        self.fila = queue.Queue()
        self.start()

    def pede(self, cenario, conta, dado=None):
        volta = queue.Queue()
        self.fila.put((cenario, conta, dado, volta))
        ok, r = volta.get()
        if not ok:
            raise r
        return r

    def run(self):
        from playwright.sync_api import sync_playwright
        pw = nav = None
        paginas = {}
        while True:
            cenario, conta, dado, volta = self.fila.get()
            try:
                if cenario is None:
                    if nav:
                        nav.close()
                    if pw:
                        pw.stop()
                    volta.put((True, None))
                    return
                if pw is None:
                    pw = sync_playwright().start()
                if nav is None:
                    nav = self._abre(pw)
                if cenario in paginas and paginas[cenario][1] >= _TROCA:
                    paginas.pop(cenario)[0].close()
                if cenario not in paginas:
                    paginas[cenario] = [self._pagina(nav, cenario), 0]
                paginas[cenario][1] += 1
                volta.put((True, paginas[cenario][0].evaluate(conta, dado)))
            except Exception as e:  # o erro volta para quem pediu
                volta.put((False, e))

    @staticmethod
    def _abre(pw):
        abre = lambda **op: pw.chromium.launch(args=["--enable-unsafe-swiftshader"], **op)
        for op in ({}, {"channel": "chrome"}, {"channel": "msedge"}):  # serve o Chrome ou o Edge do computador
            try:
                return abre(**op)
            except Exception as e:
                if "install" not in str(e) and "not found" not in str(e):
                    raise
        print("Primeira vez: baixando o navegador que desenha os sprites…", file=sys.stderr)
        instalar()
        return abre()

    @staticmethod
    def _pagina(nav, cenario):
        antes, arquivos = _arquivos(cenario)
        pg = nav.new_page()
        pg.set_default_timeout(0)
        erros = []
        pg.on("pageerror", lambda e: erros.append(str(e)))
        pg.set_content("<body></body>")
        if antes:
            pg.evaluate(antes)
        for f in arquivos:
            pg.add_script_tag(content=f.read_text("utf-8"))
            if erros:
                raise RuntimeError(f"{f.relative_to(PASTA)}: {erros[0]}")
        return pg


_motor = None
_trava = threading.Lock()


def pede(cenario, conta, dado=None):
    global _motor
    with _trava:
        if _motor is None:
            _motor = _Motor()
            atexit.register(fechar)
    return _motor.pede(cenario, conta, dado)


def fechar():
    """Fecha o navegador. É chamado sozinho quando o programa termina."""
    global _motor
    with _trava:
        m, _motor = _motor, None
    if m and m.is_alive():
        m.pede(None, None)
        m.join(10)
