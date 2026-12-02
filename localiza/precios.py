"""Fuente única de precios de N5 (EN→ES). La página incrusta TARIFAS y web/pedido.js aplica la misma fórmula (los tests comparan
Python y JS). Precios [inferencia] dentro de los rangos del prompt N5: creadores/cursos US$5–25/min, corporativo/SaaS US$15–50/min."""
from __future__ import annotations

import math

NIVELES = ["subtitulos", "voz", "voz_mezcla"]
TARIFAS = {   # US$ por minuto terminado
    "creador": {"subtitulos": 5, "voz": 12, "voz_mezcla": 25},
    "empresa": {"subtitulos": 15, "voz": 30, "voz_mezcla": 50},
}
MINIMO_MIN = 3                 # se factura como mínimo 3 minutos por pedido
DESCUENTO_PAQUETE = 0.10       # paquete mensual (4 videos o más al mes)
URGENTE = 0.30                 # entrega en 48 h en vez de 5 días hábiles
NOMBRES = {"subtitulos": {"en": "Spanish subtitles (SRT/VTT), native-reviewed", "es": "Subtítulos en español (SRT/VTT) revisados por un nativo"},
           "voz": {"en": "AI voice, reviewed line by line by a native speaker", "es": "Voz IA revisada frase por frase por un nativo"},
           "voz_mezcla": {"en": "Reviewed voice + timing fit + mix at -14 LUFS for YouTube", "es": "Voz revisada + ajuste de tiempos + mezcla a -14 LUFS para YouTube"}}


def presupuesto(minutos: float, nivel: str, cliente: str = "creador", videos_mes: int = 1, urgente: bool = False) -> dict:
    """Minutos de cada video; el total es por mes si videos_mes > 1. Redondea los minutos hacia arriba."""
    m = max(MINIMO_MIN, math.ceil(max(0.0, float(minutos or 0))))
    v = max(1, int(videos_mes or 1))
    por_min = TARIFAS[cliente][nivel]
    bruto = m * por_min * v
    desc = round(bruto * DESCUENTO_PAQUETE, 2) if v >= 4 else 0.0
    rec = round((bruto - desc) * URGENTE, 2) if urgente else 0.0
    return {"minutos_facturados": m, "por_minuto": por_min, "videos": v, "bruto": bruto, "descuento": desc, "recargo_urgente": rec, "total": round(bruto - desc + rec, 2)}
