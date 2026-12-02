"""Forma de onda REAL de las tres pistas del comparador (la firma visual de la cabecera): RMS de cada medio segundo del audio
de web/media/*.mp4, normalizado 0–1. Salida: web/ondas.json. Uso: python scripts/ondas.py (necesita ffmpeg)"""
from __future__ import annotations

import array
import json
import math
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PISTAS = ["original-en", "ia-sin-revisar-es", "revisado-es"]
SR, VENTANA = 8000, 0.5


def rms(pista: str) -> list[float]:
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ROOT / "web" / "media" / f"{pista}.mp4"), "-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = array.array("h", pcm)
    n = int(SR * VENTANA)
    return [math.sqrt(sum(x * x for x in a[i:i + n]) / max(1, len(a[i:i + n]))) for i in range(0, len(a), n)]


def main():
    datos = {p: rms(p) for p in PISTAS}
    tope = max(max(v) for v in datos.values()) or 1
    out = {p: [round(x / tope, 3) for x in v] for p, v in datos.items()}
    (ROOT / "web" / "ondas.json").write_text(json.dumps(out), encoding="utf-8")
    print({p: len(v) for p, v in out.items()})


if __name__ == "__main__":
    main()
