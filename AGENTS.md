# AGENTS.md · N5 Doblaje EN→ES verificado

Negocio sobre la prueba técnica PP5 (`pp05-doblaje-en-es`: pipeline con aprobación humana frase por frase).

| Qué | Dónde / comando |
|---|---|
| Precios (fuente única) y presupuesto | `localiza/precios.py` (la página los incrusta; `web/pedido.js` repite la fórmula y los tests comparan) |
| Forma de onda de la cabecera | `python scripts/ondas.py` → `web/ondas.json` |
| Página /spanish-dubbing/ y /es/doblaje/ | `python scripts/build_site.py` → `site/` (Vercel `n05-doblaje-espanol-verificado`, Root Directory `site`) |
| Verificación (axe, móvil, comparador real, presupuesto) | `python scripts/verify_site.py` → `verificacion/resultados.json` |
| Costo interno por minuto | `python scripts/costo_interno.py` (no se publica) |
| Pruebas | `python -m unittest discover -s tests -t .` |

## Reglas
- **Prohibido sin aprobación de Jeremy:** enviar mensajes, publicar, clonar voces, procesar contenido sin derechos.
- Solo inglés → español. Clonación de voz solo con el consentimiento escrito de la persona (`negocio/CONSENTIMIENTO-VOZ.md`).
- Las muestras para prospectos son privadas: nunca se publican ni se suben a sitios públicos.
- Sin spam en comentarios ni mensajes masivos.
