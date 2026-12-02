# DECISIONES · N5

| Fecha | Decisión | Por qué |
|---|---|---|
| 2026-12-02 | El comparador usa los tres videos de PP5 (original, IA sin revisar, revisada), copiados a `web/media/` (4,4 MB). | Son contenido propio (canal ficticio, voces sintéticas Piper y de Windows); el prompt pide «original / IA cruda / revisada». |
| 2026-12-02 | Un solo `<video>` con tres botones que cambian la fuente conservando el segundo, en vez de tres reproductores. | Comparar es oír la misma frase en las tres versiones; con tres reproductores hay que sincronizar a mano. |
| 2026-12-02 | Forma de onda real (RMS de 0,5 s) como firma; barras con clases `b0…b20`. | La CSP prohíbe estilos en línea (`style-src 'self'`): las alturas van en clases, no en `style=""`. |
| 2026-12-02 | Precios por minuto: creadores 5 / 12 / 25, empresas 15 / 30 / 50; mínimo 3 min; paquete mensual −10 %; urgente +30 %. **[inferencia]** | Dentro de los rangos del prompt (US$5–25 y US$15–50). Mínimo, descuento y recargo son propuesta mía; **Jeremy debe aprobarlos.** |
| 2026-12-02 | Gigs de Fiverr y niveles de Upwork derivados de esos precios por minuto. | Coherencia entre plataformas. |
| 2026-12-02 | Costo interno: minutos de revisión **estimados** (4 / 8 / 14 por minuto de video), no medidos. | PP5 no registró el tiempo de revisión. Medirlo en los primeros pedidos y ajustar `MIN_TRABAJO`. |
| 2026-12-02 | El pedido abre un correo (mailto) con el presupuesto; el pago va por enlace de Creem cuando Jeremy confirme. | No hay backend ni cuenta de pago configurada; la CSP tiene `form-action 'none'`. |
| 2026-12-02 | Guía de YouTube redactada sin capturas y con aviso de que la interfaz cambia y de que la función puede no estar activa en el canal. | No puedo comprobar la interfaz actual de YouTube Studio desde aquí sin una cuenta; mejor un aviso honesto que una captura vieja. |
| 2026-12-02 | Fuentes: Unbounded 700, Onest 400/700, Azeret Mono 400 (OFL-1.1, Fontsource 5.3 vía jsDelivr). | Combinación no usada en otros proyectos; permiso de descargas abiertas (2026-12-02). |

## 2026-12-02 · Precios aprobados y Creem

- **Precios aprobados por delegación**: Jeremy delegó la aprobación en el chat el 2026-12-02 («sé tú el juez»). Se aprueban los precios ya publicados; se revisan tras el primer cliente real con horas medidas.
- Productos creados en Creem (merchant of record, tienda Jeiperd, modo live, categoría fiscal «Digital goods or service»). Solo productos de precio fijo; lo que es «desde» o a medida sigue por presupuesto.
- La página muestra una sección «Contratar / Buy» generada por `scripts/creem.py` a partir de `negocio/creem-links.json`.

| Producto | Precio | Enlace de pago |
|---|---|---|
| Spanish subtitles · 10-minute video | US$50 | https://www.creem.io/payment/prod_kUljplf3XzpxLBnu4LD3Z |
| Spanish AI voice, reviewed · 10-minute video | US$120 | https://www.creem.io/payment/prod_30VuON2HOHykN1uxLTyJuC |
| Spanish voice + timing + mix · 10-minute video | US$250 | https://www.creem.io/payment/prod_1cUn8eeL4aK5301o3WhRgm |

