# N5 · Doblaje y subtítulos EN→ES revisados por un nativo

> **¿Lo quieres hecho en tu negocio?** Este repositorio es la demo de un servicio de Jeiperd Solutions:
> [Todos los servicios](https://jeiperd-servicios.vercel.app/es/todos-los-servicios/) · [English](https://jeiperd-servicios.vercel.app/all-services/)

Negocio de versiones en español para creadores, cursos y SaaS: la IA hace el borrador y Jeremy, hispanohablante nativo, aprueba cada frase con el glosario del cliente antes de grabar. Entrega pista de audio para el audio multilenguaje de YouTube (-14 LUFS), subtítulos y metadatos en español. **Solo de inglés a español.**

Página: https://n05-doblaje-espanol-verificado.vercel.app/es/doblaje/ · English: https://n05-doblaje-espanol-verificado.vercel.app/spanish-dubbing/

> **La demo es nuestra:** el tutorial de Excel y el canal «Spreadsheet Shortcuts» son ficticios y se hicieron en PP5 con voces sintéticas; no hay contenido ajeno.

![Página, modo oscuro](docs/capturas/pagina-oscuro.png)
![Comparador](docs/capturas/comparador.png)
![Móvil](docs/capturas/movil-oscuro.png)

## Qué incluye
- **Cabecera con la forma de onda real** de las tres pistas (RMS cada medio segundo, `scripts/ondas.py`).
- **Comparador:** un reproductor y tres versiones del mismo minuto (original, IA sin revisar, revisada). Al cambiar de versión conserva el segundo, sigue sonando y cambia los subtítulos.
- **Pedido con presupuesto al instante:** minutos, nivel, tipo de cliente, videos al mes, urgencia, voz, variante y glosario; abre un correo con el pedido (no se envía nada a ningún servidor).
- **Calculadora interna de costo** (`scripts/costo_interno.py`): APIs + minutos de revisión a la tarifa objetivo → margen y hora efectiva por nivel.
- **Negocio** (`negocio/`): términos EN/ES, consentimiento de voz, guía para subir la pista a YouTube EN/ES, plantilla de glosario, textos de Upwork/Contra/Fiverr/Whop, prospección (borradores), CRM y productos de Creem.

## Resultados medidos (`verificacion/resultados.json`)
| Medición | Resultado |
|---|---|
| Comparador en el navegador: reproducir, saltar al segundo 9 y cambiar a «IA sin revisar» | cambia de pista, sigue en el segundo 11,5 y sonando, subtítulos de la nueva versión visibles |
| Presupuesto en la página (12 min, voz con mezcla, empresa, 4 videos/mes, urgente) | US$2.808 = cálculo en Python |
| Presupuesto JS = Python en 7 casos | sí |
| Forma de onda | 3 pistas × 122 barras, del audio real |
| Margen con los supuestos por defecto | positivo en los 6 precios (los minutos de revisión son estimados, no medidos) |
| Accesibilidad (axe, EN y ES, claro y oscuro) | 0 violaciones |
| Móvil 390 px sin scroll horizontal | sí |
| Errores de JavaScript | 0 |
| Pruebas | 7/7 OK |

## Cómo correrlo
```
pip install -r requirements.txt
python scripts/ondas.py
python scripts/build_site.py
python scripts/verify_site.py        # usa Edge (H.264) para reproducir los mp4
python scripts/costo_interno.py --tarifa-hora 25
python -m unittest discover -s tests -t .
```

Autor: Jeremy López · Jeiperd Solutions · English: [README.en.md](README.en.md) · Licencia MIT
