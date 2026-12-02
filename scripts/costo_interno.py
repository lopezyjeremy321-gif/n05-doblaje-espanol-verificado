"""Calculadora INTERNA de costo por minuto terminado (no se publica en la página). Suma APIs + minutos de revisión de Jeremy
valorados a su tarifa objetivo, y compara con el precio de venta para ver el margen. Todos los supuestos son parámetros:
cámbielos con datos reales de los primeros pedidos.

Uso: python scripts/costo_interno.py [--tarifa-hora 25] [--tts-por-min 0] [--traduccion-por-min 0.02] [--json]

Supuestos por defecto [inferencia, ajustar con datos reales]:
- Reconocimiento (Whisper local) y voz (Piper local): US$0 de API; solo electricidad, despreciable.
- Traducción con un LLM de pago: ~150 palabras/min de video → unos pocos miles de tokens con el glosario y la revisión: US$0,02/min.
- Si el cliente pide una voz comercial de pago, poner su costo por minuto en --tts-por-min.
- Minutos de trabajo de Jeremy por minuto de video: ESTIMADOS, todavía no medidos (PP5 no registró el tiempo de revisión).
  Valores: subtítulos 4, voz 8, voz+mezcla 14. Medirlos en los primeros pedidos y cambiar MIN_TRABAJO."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from localiza.precios import NIVELES, TARIFAS  # noqa: E402

MIN_TRABAJO = {"subtitulos": 4, "voz": 8, "voz_mezcla": 14}   # minutos de Jeremy por minuto de video
COMISION_PAGO = 0.05                                          # pasarela / plataforma, aproximado


def costo(nivel: str, tarifa_hora: float, tts: float, traduccion: float) -> dict:
    api = traduccion + (tts if nivel != "subtitulos" else 0)
    trabajo = MIN_TRABAJO[nivel] / 60 * tarifa_hora
    filas = {}
    for cliente, precios in TARIFAS.items():
        precio = precios[nivel]
        neto = precio * (1 - COMISION_PAGO)
        filas[cliente] = {"precio": precio, "neto_tras_comision": round(neto, 2), "margen_sobre_trabajo_y_api": round(neto - api - trabajo, 2),
                          "hora_efectiva": round((neto - api) / (MIN_TRABAJO[nivel] / 60), 2)}
    return {"nivel": nivel, "api_por_min": round(api, 3), "trabajo_por_min": round(trabajo, 2), "minutos_de_trabajo": MIN_TRABAJO[nivel], **filas}


def main():
    ap = argparse.ArgumentParser(description="Costo interno por minuto terminado")
    ap.add_argument("--tarifa-hora", type=float, default=25.0)
    ap.add_argument("--tts-por-min", type=float, default=0.0)
    ap.add_argument("--traduccion-por-min", type=float, default=0.02)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    res = [costo(n, a.tarifa_hora, a.tts_por_min, a.traduccion_por_min) for n in NIVELES]
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
        return
    print(f"Tarifa objetivo US${a.tarifa_hora:g}/h · voz de pago US${a.tts_por_min:g}/min · traducción US${a.traduccion_por_min:g}/min · comisión {COMISION_PAGO:.0%}")
    for r in res:
        print(f"\n{r['nivel']}: API US${r['api_por_min']}/min, trabajo {r['minutos_de_trabajo']} min (US${r['trabajo_por_min']}/min)")
        for c in TARIFAS:
            x = r[c]
            aviso = "  ⚠ por debajo de la tarifa objetivo" if x["margen_sobre_trabajo_y_api"] < 0 else ""
            print(f"  {c:8s} precio US${x['precio']:>3}/min → margen US${x['margen_sobre_trabajo_y_api']:>6}/min · hora efectiva US${x['hora_efectiva']}{aviso}")


if __name__ == "__main__":
    main()
