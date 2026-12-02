"""Pruebas de N5: contraste de tokens, presupuesto JS = Python, reglas de precio, ondas reales, costo interno, textos."""
import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

from localiza.precios import DESCUENTO_PAQUETE, MINIMO_MIN, TARIFAS, URGENTE, presupuesto

ROOT = Path(__file__).resolve().parent.parent


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PARES = {"texto": ("#1a1724", "#faf6f0"), "apagado": ("#4d4858", "#ffffff"), "apagado en crema": ("#4d4858", "#faf6f0"), "apagado en total": ("#4d4858", "#f0e9df"),
         "enlace": ("#5a3fc0", "#faf6f0"), "enlace en tarjeta": ("#5a3fc0", "#ffffff"), "botón activo": ("#ffffff", "#5a3fc0"), "peligro": ("#a3201a", "#ffffff"),
         "héroe": ("#f5f1ff", "#1a1033"), "héroe apagado": ("#d4ccef", "#1a1033"), "registro": ("#ffe1a8", "#1a1033"), "nombre de pista": ("#d4ccef", "#1a1033"), "botón": ("#1a1033", "#ffe1a8"),
         "oscuro texto": ("#f3eff8", "#110d18"), "oscuro tarjeta": ("#f3eff8", "#19141f"), "oscuro apagado": ("#cbc4d6", "#19141f"), "oscuro apagado total": ("#cbc4d6", "#231d2b"),
         "oscuro enlace": ("#c3b4ff", "#110d18"), "oscuro enlace tarjeta": ("#c3b4ff", "#19141f"), "oscuro botón activo": ("#19141f", "#c3b4ff"), "oscuro peligro": ("#ff9e96", "#19141f"),
         "oscuro héroe": ("#f5f1ff", "#0f0920"), "oscuro héroe apagado": ("#d4ccef", "#0f0920")}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")


class Contraste(unittest.TestCase):
    def test_tokens(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)


class Presupuesto(unittest.TestCase):
    CASOS = [(10, "voz", "creador", 1, False), (1, "subtitulos", "creador", 1, False), (2.2, "voz_mezcla", "empresa", 1, True), (12, "voz", "creador", 4, False),
             (8, "voz_mezcla", "creador", 6, True), (0, "subtitulos", "empresa", 0, False), (59.5, "voz", "empresa", 2, False)]

    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        c = {"TARIFAS": TARIFAS, "MINIMO_MIN": MINIMO_MIN, "DESCUENTO_PAQUETE": DESCUENTO_PAQUETE, "URGENTE": URGENTE}
        js = (f"const N5=require({json.dumps(str(ROOT / 'web' / 'pedido.js'))});const c={json.dumps(c)};"
              f"console.log(JSON.stringify({json.dumps(self.CASOS)}.map(([m,n,cl,v,u])=>N5.presupuesto(c,m,n,cl,v,u))))")
        out = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(out, [presupuesto(*x) for x in self.CASOS])

    def test_reglas(self):
        self.assertEqual(presupuesto(1, "subtitulos")["minutos_facturados"], MINIMO_MIN)          # mínimo
        self.assertEqual(presupuesto(2.2, "voz")["minutos_facturados"], 3)                        # redondea hacia arriba
        self.assertEqual(presupuesto(10, "voz")["total"], 120)
        p = presupuesto(10, "voz", videos_mes=4)
        self.assertEqual((p["bruto"], p["descuento"], p["total"]), (480, 48.0, 432.0))           # paquete
        self.assertEqual(presupuesto(10, "voz", urgente=True)["total"], 156.0)                   # +30 %


class Ondas(unittest.TestCase):
    def test_tres_pistas_reales(self):
        d = json.loads((ROOT / "web" / "ondas.json").read_text(encoding="utf-8"))
        self.assertEqual(sorted(d), ["ia-sin-revisar-es", "original-en", "revisado-es"])
        self.assertEqual({len(v) for v in d.values()}, {122})                                    # 61 s en ventanas de 0,5 s
        self.assertTrue(all(0 <= x <= 1 for v in d.values() for x in v))
        self.assertNotEqual(d["ia-sin-revisar-es"], d["revisado-es"])


class CostoInterno(unittest.TestCase):
    def test_margen_positivo_con_supuestos_por_defecto(self):
        out = subprocess.run([sys.executable, str(ROOT / "scripts" / "costo_interno.py"), "--json"], capture_output=True, text=True, check=True).stdout
        for fila in json.loads(out):
            for c in TARIFAS:
                self.assertGreater(fila[c]["margen_sobre_trabajo_y_api"], 0, (fila["nivel"], c))


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("negocio", "web", "scripts", "localiza"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".html", ".css", ".yaml"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)


if __name__ == "__main__":
    unittest.main()
