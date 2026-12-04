"""Verificación de N5: axe (WCAG 2.2 AA + buenas prácticas) en EN y ES, claro y oscuro; móvil sin scroll horizontal; el
comparador usado de verdad (se reproduce, se salta al segundo 9, se cambia de versión y se comprueba que conserva el segundo,
cambia la pista y los subtítulos); el presupuesto (se rellenan campos y se lee el total); guías y medios servidos.
Salida: verificacion/sitio.json y verificacion/resultados.json"""
import functools
import json
import re
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from localiza.precios import presupuesto  # noqa: E402

TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/spanish-dubbing/", "/es/doblaje/")
PAGINAS_NUEVAS = ("/spanish-subtitles/", "/es/subtitulos-espanol/")   # sin comparador: solo axe y móvil


class Q(SimpleHTTPRequestHandler):
    """Con Range (para poder saltar en el video) y text/javascript para .js en Windows."""
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)

    def send_head(self):
        rng = self.headers.get("Range")
        path = Path(self.translate_path(self.path))
        if not rng or not path.is_file():
            return super().send_head()
        datos = path.read_bytes()
        a, _, b = rng.replace("bytes=", "").partition("-")
        a, b = int(a or 0), int(b) if b else len(datos) - 1
        trozo = datos[a:b + 1]
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(str(path)))
        self.send_header("Content-Range", f"bytes {a}-{b}/{len(datos)}")
        self.send_header("Content-Length", str(len(trozo)))
        self.send_header("Accept-Ranges", "bytes")
        self.end_headers()
        import io
        return io.BytesIO(trozo)


def main():
    s = ThreadingHTTPServer(("127.0.0.1", 4480), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:4480"
    out = {"axe": {}}
    axe = Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    errores = []
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge")   # Edge trae H.264 para reproducir los mp4
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in PAGINAS + PAGINAS_NUEVAS:
                pg.goto(base + path)
                pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(base + PAGINAS[1])
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            if scheme == "light":
                pg.screenshot(path=str(ROOT / "web" / "og.png"), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
            ctx.close()
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.on("console", lambda m: errores.append(m.text) if m.type == "error" else None)
        pg.goto(base + PAGINAS[1])
        # comparador: reproducir la versión revisada, ir al segundo 9 y cambiar a «IA sin revisar» sin parar
        pg.evaluate("(async () => { const v = document.getElementById('comparador-video'); v.muted = true; await v.play(); v.currentTime = 9; })()")
        pg.wait_for_timeout(1200)
        pg.click('[data-version="ia-sin-revisar-es"]')
        pg.wait_for_function("(() => { const v = document.getElementById('comparador-video'); return v.src.includes('ia-sin-revisar') && v.readyState >= 1 && v.currentTime > 5; })()", timeout=15000)
        pg.wait_for_timeout(1500)
        cmp = pg.evaluate("""(() => { const v = document.getElementById('comparador-video');
            const t = v.textTracks[0]; const cue = t && t.activeCues && t.activeCues[0];
            return {src: v.src.split('/').pop(), segundo: Math.round(v.currentTime * 10) / 10, sonando: !v.paused,
                    subtitulos: t ? t.mode : null, subtitulo_activo: cue ? cue.text : null,
                    pulsado: [...document.querySelectorAll('[data-version]')].filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.dataset.version),
                    anuncio: document.getElementById('comparador-estado').textContent}; })()""")
        pg.locator(".comparador").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "comparador.png"))
        # presupuesto: 12 min, voz con mezcla, empresa, 4 videos/mes, urgente
        pg.fill("#f-minutos", "12")
        pg.select_option("#f-nivel", "voz_mezcla")
        pg.select_option("#f-cliente", "empresa")
        pg.fill("#f-videos", "4")
        pg.select_option("#f-urgente", "si")
        total = pg.inner_text("#pedido-total")
        detalle = pg.inner_text("#pedido-detalle")
        esperado = presupuesto(12, "voz_mezcla", "empresa", 4, True)
        archivos = {}
        for f in ("/docs/GUIA-YOUTUBE.md", "/docs/TERMINOS.md", "/docs/CONSENTIMIENTO-VOZ.md", "/docs/GLOSARIO-PLANTILLA.yaml", "/media/revisado-es.mp4", "/media/ia-sin-revisar-es.vtt", "/media/original-en.vtt"):
            r = pg.request.get(base + f)
            archivos[f] = r.status == 200 and len(r.body()) > 200
        barras = pg.locator(".barras i").count()
        ctx.close()
        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        for path in PAGINAS + PAGINAS_NUEVAS:
            pg.goto(base + path)
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(base + PAGINAS[1])
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        b.close()
    s.shutdown()
    out.update({"comparador": cmp, "presupuesto": {"total": total, "detalle": detalle, "esperado": esperado}, "archivos": archivos, "barras_de_onda": barras, "errores_js": errores})
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"], cwd=ROOT, capture_output=True, text=True)
    n = re.search(r"Ran (\d+) tests", pruebas.stderr)
    total_num = float(re.sub(r"[^\d,]", "", total).replace(",", ".")) if total else 0
    res = {"fecha": "2026-12-02", "comparador": cmp, "presupuesto_caso": {"pedido": "12 min, voz con mezcla, empresa, 4 videos/mes, urgente", "pagina": total, "python": esperado["total"]},
           "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]), "errores_js": len(errores),
           "movil_sin_scroll_horizontal": all(v for k, v in out.items() if k.startswith("movil_")),
           "pruebas": {"ejecutadas": int(n.group(1)) if n else 0, "ok": pruebas.returncode == 0, "saltadas": pruebas.stderr.count("skipped")}}
    res["criterios"] = {
        "comparador_cambia_de_version": cmp["src"] == "ia-sin-revisar-es.mp4" and cmp["pulsado"] == ["ia-sin-revisar-es"],
        "comparador_conserva_el_segundo": cmp["segundo"] >= 9,
        "comparador_sigue_sonando": cmp["sonando"],
        "comparador_cambia_subtitulos": cmp["subtitulos"] == "showing" and bool(cmp["subtitulo_activo"]),
        "presupuesto_igual_que_python": abs(total_num - esperado["total"]) < 0.01,
        "ondas_3x122_barras": barras == 3 * 122, "guias_y_medios_servidos": all(archivos.values()),
        "axe_0": out["axe_total"] == 0, "movil_ok": res["movil_sin_scroll_horizontal"], "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"],
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps(out["axe"], ensure_ascii=False))


if __name__ == "__main__":
    main()
