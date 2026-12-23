"""Exporta la presentación a PDF y PNG, y lista los problemas que encuentra.

Uso: python3 exportar.py presentacion.html [--leer]
Solo necesita Google Chrome (o Chromium). Los archivos quedan en la carpeta "exportado", al lado del HTML.
"""
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CHROMES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
]


def buscar_chrome():
    for candidato in CHROMES:
        ruta = shutil.which(candidato)
        if ruta:
            return ruta
    sys.exit("No encontré Google Chrome. Abrí el HTML en tu navegador y usá Imprimir > Guardar como PDF.")


def correr(chrome, url, *opciones, listo=None):
    """Con `listo`, corta Chrome apenas el archivo está completo: a veces no se cierra solo."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) if sys.version_info >= (3, 10) \
            else tempfile.TemporaryDirectory() as perfil:
        orden = [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                 f"--user-data-dir={perfil}", "--virtual-time-budget=6000", "--window-size=1920,1080",
                 *opciones, url]
        try:
            return subprocess.run(orden, capture_output=True, text=True, encoding="utf-8", timeout=45).stdout
        except subprocess.TimeoutExpired as corte:
            if listo and listo.exists() and listo.stat().st_size:
                return ""
            salida = corte.stdout or b""
            return salida.decode("utf-8") if isinstance(salida, bytes) else salida


def main():
    rutas = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(rutas) != 1:
        sys.exit(__doc__)
    origen = Path(rutas[0]).resolve()
    chrome, url = buscar_chrome(), origen.as_uri()
    carpeta = origen.parent / "exportado"
    carpeta.mkdir(exist_ok=True)

    modo = "leer" if "--leer" in sys.argv else "vivo"
    dom = correr(chrome, f"{url}?revisar={modo}", "--dump-dom")
    dato = re.search(r'<script type="application/json" id="revision">(.*?)</script>', dom, re.S)
    if not dato:
        sys.exit("No pude revisar el HTML. ¿Está hecho sobre plantilla.html?")
    revision = json.loads(html.unescape(dato.group(1)))

    pdf = carpeta / f"{origen.stem}.pdf"
    trabajos = [(url, ("--no-pdf-header-footer", f"--print-to-pdf={pdf}"), pdf)]
    for n in range(1, revision["total"] + 1):
        png = carpeta / f"{origen.stem}-{n:02d}.png"
        trabajos.append((f"{url}?n={n}", (f"--screenshot={png}",), png))
    for _, _, archivo in trabajos:
        archivo.unlink(missing_ok=True)
    with ThreadPoolExecutor(3) as grupo:
        list(grupo.map(lambda t: correr(chrome, t[0], *t[1], listo=t[2]), trabajos))
    faltan = [a.name for _, _, a in trabajos if not a.exists()]

    for e in revision["errores"]:
        print("ERROR  ", e)
    for a in revision["avisos"]:
        print("AVISO  ", a)
    print(f"\n{revision['total']} diapositivas, {len(revision['errores'])} errores, {len(revision['avisos'])} avisos. "
          f"Tipografías: {', '.join(revision['familias'])}.")
    print(f"No se generó: {', '.join(faltan)}" if faltan else f"PDF y PNG en {carpeta}. Ahora mirá cada imagen.")
    sys.exit(1 if revision["errores"] or faltan else 0)


if __name__ == "__main__":
    main()
