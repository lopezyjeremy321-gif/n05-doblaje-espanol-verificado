"""Genera site/: /spanish-dubbing/ (EN, también en /) y /es/doblaje/ (ES, también en /es/), con la forma de onda real de las tres
pistas como firma, el comparador (original / IA sin revisar / revisada), proceso, precios, pedido con presupuesto automático,
glosario, consentimiento de voz, preguntas, guía de YouTube y términos. Uso: python scripts/ondas.py && python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from localiza.precios import DESCUENTO_PAQUETE, MINIMO_MIN, NIVELES, NOMBRES, TARIFAS, URGENTE  # noqa: E402

SITE = ROOT / "site"
URL = "https://n05-doblaje-espanol-verificado.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n05-doblaje-espanol-verificado"
CASO = "https://pp05-doblaje-en-es.vercel.app"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
WHOP = "https://whop.com/jeiperdclips/muestra-gratis-de-1-minuto-free-1-minute-sample/"
E = html.escape
VERSIONES = [("original-en", "en"), ("ia-sin-revisar-es", "es"), ("revisado-es", "es")]
DOCS = [("GUIA-YOUTUBE.md", "YouTube multi-language audio: upload guide", "Guía para subir la pista a YouTube"), ("TERMINOS.md", "Terms (EN/ES)", "Términos (ES/EN)"),
        ("CONSENTIMIENTO-VOZ.md", "Voice consent form", "Consentimiento de voz"), ("GLOSARIO-PLANTILLA.yaml", "Glossary template", "Plantilla de glosario")]

T = {
    "en": {"path": "/spanish-dubbing/", "other": "/es/doblaje/", "ol": "Español", "title": "Spanish dubbing and subtitles, reviewed by a native speaker",
           "desc": "English-to-Spanish versions of your videos and courses: AI translation and voice, then every line reviewed by a native Spanish speaker, with your glossary. Audio track ready for YouTube multi-language audio, subtitles and metadata.",
           "skip": "Skip to content", "tag": "Jeiperd Solutions", "reg": "Same minute, three versions",
           "h1": "Spanish dubbing for YouTube videos and courses, reviewed by a native speaker",
           "hero": "YouTube's auto-dub says “SLOOKUP”, and your Spanish-speaking viewers notice. I make Spanish versions of English videos, courses and product demos. AI does the first draft; I'm a native Spanish speaker and I approve every line, with your glossary, before a single word is recorded. You get an audio track for YouTube's multi-language feature, subtitles and a Spanish title and description.",
           "cta": "Listen to the comparison", "cta2": "Get a free 1-minute sample",
           "ondas": ["Original (English)", "AI, not reviewed", "Reviewed by Jeremy"],
           "cmp_h": "Compare: same minute, three versions", "cmp_p": "A demo Excel tutorial made for this purpose (fictitious channel, synthetic voices). Switch versions while it plays: it keeps your place. Turn on captions to read along.",
           "cmp_btn": ["Original (EN)", "AI, not reviewed", "Reviewed"], "cmp_anuncio": ["Playing the original in English", "Playing the AI version without review", "Playing the version reviewed by Jeremy"],
           "dif_h": "What the review fixed in this minute", "dif": ["“SLOOKUP”, a function that doesn't exist, became BUSCARX (Spanish Excel's XLOOKUP).", "The error “N slash A” became #N/D, as Spanish Excel shows it.", "The channel name stayed in English instead of being translated.", "Four lines were too long to fit their time and were rewritten shorter, instead of speeding up the voice.", "Glossary terms said correctly: 5 of 5 reviewed vs. 2 of 5 unreviewed."],
           "caso": "Full case study, measurements and pipeline (P5)",
           "proc_h": "How it works", "proc": ["You send the link and your glossary (product names, terms you never translate).", "AI transcribes and proposes a translation that fits the timing of each line.", "I review and approve every line. Nothing is recorded until 100% is approved, and the approval is logged.", "Voice, timing fit and mix at -14 LUFS, then subtitles (SRT/VTT) and Spanish title, description and thumbnail text.", "Delivery in a shared folder, with a guide to add the track on YouTube."],
           "plazo": "Standard delivery: 5 business days for up to 20 minutes. Urgent (48 h): +30%.",
           "precio_h": "Prices per finished minute", "cols": ["Level", "Creators and courses", "Companies and SaaS"],
           "precio_notas": [f"Minimum {MINIMO_MIN} minutes per order. Monthly package (4 videos or more a month): {int(DESCUENTO_PAQUETE * 100)}% off.", "English to Spanish only. Latin American Spanish by default; Spain Spanish on request.", "Free 1-minute sample of your own video before you pay anything."],
           "ped_h": "Order and instant quote", "ped_p": "Nothing is sent to a server: the button opens an email with your order for you to review and send. Payment by link once I confirm the files.",
           "f": {"enlace": "Video link (YouTube, Drive, Dropbox…)", "minutos": "Minutes per video", "videos": "Videos per month", "nivel": "Level", "cliente": "Client type", "voz": "Voice", "variante": "Spanish variant", "glosario": "Glossary (one term per line: English = Spanish)", "urgente": "Delivery"},
           "o": {"creador": "Creator or course", "empresa": "Company or SaaS", "masc": "Male", "fem": "Female", "igual": "Match the original", "latam": "Latin American", "espana": "Spain", "normal": "Standard (5 business days)", "urg": "Urgent (48 h, +30%)"},
           "total": "Estimated total", "ped_btn": "Prepare the order email",
           "txt": {"detalle": "{m} min × {p}/min × {v} video(s).", "desc": "Package discount: −{d}.", "urg": "Urgent: +{u}.", "total": "Estimated total"},
           "glo_h": "Your glossary", "glo_p": "Brand and product names, technical terms and words you never translate. I add every correction to it, so the next video is right from the first draft.",
           "voz_h": "Voice consent", "voz_p": "By default the Spanish voice is a licensed synthetic voice, not a copy of anyone. I clone a voice (yours or a narrator's) only with that person's written consent, and only for your project.",
           "faq_h": "Questions", "faq": [("Does it sound robotic?", "It sounds like a good synthetic voice, not a studio actor. The difference from auto-dub is that the words, terms and timing are right, because a person reviewed every line. Listen to the comparison above."),
                                         ("Male or female voice?", "Either; by default it matches the original speaker. You can hear a sample before the full order."),
                                         ("Latin American or Spain Spanish?", "Latin American (neutral) by default, which reaches most Spanish speakers in the Americas and the US. Spain Spanish on request, with its own vocabulary."),
                                         ("Can you do Spanish to English?", "No. I only work English to Spanish, into my native language."),
                                         ("Do I need rights to the video?", "Yes: you confirm you own the content or have the right to localize it. I don't process videos without that.")],
           "docs_h": "Guides and terms", "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)"},
    "es": {"path": "/es/doblaje/", "other": "/spanish-dubbing/", "ol": "English", "title": "Doblaje y subtítulos al español revisados por un nativo",
           "desc": "Versiones en español de sus videos y cursos en inglés: traducción y voz con IA, y después cada frase revisada por un hispanohablante nativo con su glosario. Pista de audio lista para el audio multilenguaje de YouTube, subtítulos y metadatos.",
           "skip": "Saltar al contenido", "tag": "Jeiperd Solutions", "reg": "El mismo minuto, tres versiones",
           "h1": "Doblaje al español para videos de YouTube y cursos, revisado por un nativo",
           "hero": "El autodoblaje de YouTube dice «SLOOKUP», y su público hispano lo nota. Hago versiones en español de videos, cursos y demos de producto en inglés. La IA hace el primer borrador; yo soy hispanohablante nativo y apruebo cada frase, con su glosario, antes de grabar una sola palabra. Recibe una pista de audio para la función multilenguaje de YouTube, subtítulos, y título y descripción en español.",
           "cta": "Escuche la comparación", "cta2": "Pida una muestra gratis de 1 minuto",
           "ondas": ["Original (inglés)", "IA sin revisar", "Revisada por Jeremy"],
           "cmp_h": "Compare: el mismo minuto, tres versiones", "cmp_p": "Un tutorial de Excel de demostración hecho para esto (canal ficticio, voces sintéticas). Cambie de versión mientras suena: conserva el segundo. Active los subtítulos para leer a la vez.",
           "cmp_btn": ["Original (EN)", "IA sin revisar", "Revisada"], "cmp_anuncio": ["Suena el original en inglés", "Suena la versión de IA sin revisar", "Suena la versión revisada por Jeremy"],
           "dif_h": "Lo que corrigió la revisión en este minuto", "dif": ["«SLOOKUP», una función que no existe, pasó a BUSCARX.", "El error «N barra A» pasó a #N/D, como lo muestra Excel en español.", "El nombre del canal se quedó en inglés en vez de traducirse.", "Cuatro frases no cabían en su tiempo y se reescribieron más cortas, en vez de acelerar la voz.", "Términos del glosario bien dichos: 5 de 5 en la revisada frente a 2 de 5 sin revisar."],
           "caso": "Caso completo, mediciones y pipeline (P5)",
           "proc_h": "Cómo funciona", "proc": ["Me envía el enlace y su glosario (nombres de producto, términos que nunca se traducen).", "La IA transcribe y propone una traducción que cabe en el tiempo de cada frase.", "Reviso y apruebo cada frase. No se graba nada hasta tener el 100 % aprobado, y la aprobación queda registrada.", "Voz, ajuste de tiempos y mezcla a -14 LUFS; después subtítulos (SRT/VTT) y título, descripción y texto de miniatura en español.", "Entrega en una carpeta compartida, con una guía para añadir la pista en YouTube."],
           "plazo": "Entrega normal: 5 días hábiles hasta 20 minutos. Urgente (48 h): +30 %.",
           "precio_h": "Precios por minuto terminado", "cols": ["Nivel", "Creadores y cursos", "Empresas y SaaS"],
           "precio_notas": [f"Mínimo {MINIMO_MIN} minutos por pedido. Paquete mensual (4 videos o más al mes): {int(DESCUENTO_PAQUETE * 100)} % de descuento.", "Solo de inglés a español. Español latino por defecto; de España si lo pide.", "Muestra gratis de 1 minuto de su propio video antes de pagar nada."],
           "ped_h": "Pedido y presupuesto al instante", "ped_p": "No se envía nada a ningún servidor: el botón abre un correo con su pedido para que lo revise y lo envíe. El pago va por enlace cuando confirme los archivos.",
           "f": {"enlace": "Enlace del video (YouTube, Drive, Dropbox…)", "minutos": "Minutos por video", "videos": "Videos al mes", "nivel": "Nivel", "cliente": "Tipo de cliente", "voz": "Voz", "variante": "Variante de español", "glosario": "Glosario (un término por línea: inglés = español)", "urgente": "Entrega"},
           "o": {"creador": "Creador o curso", "empresa": "Empresa o SaaS", "masc": "Masculina", "fem": "Femenina", "igual": "Como el original", "latam": "Latino", "espana": "De España", "normal": "Normal (5 días hábiles)", "urg": "Urgente (48 h, +30 %)"},
           "total": "Total estimado", "ped_btn": "Preparar el correo del pedido",
           "txt": {"detalle": "{m} min × {p}/min × {v} video(s).", "desc": "Descuento por paquete: −{d}.", "urg": "Urgente: +{u}.", "total": "Total estimado"},
           "glo_h": "Su glosario", "glo_p": "Nombres de marca y de producto, términos técnicos y palabras que nunca se traducen. Cada corrección se añade, así el siguiente video sale bien desde el primer borrador.",
           "voz_h": "Consentimiento de voz", "voz_p": "Por defecto la voz en español es una voz sintética con licencia, no la copia de nadie. Solo clono una voz (la suya o la de un narrador) con el consentimiento escrito de esa persona, y solo para su proyecto.",
           "faq_h": "Preguntas", "faq": [("¿Suena robótico?", "Suena a una buena voz sintética, no a un actor de estudio. La diferencia con el autodoblaje es que las palabras, los términos y los tiempos están bien, porque una persona revisó cada frase. Escuche la comparación de arriba."),
                                         ("¿Voz masculina o femenina?", "Cualquiera; por defecto, como la del original. Puede oír una muestra antes del pedido completo."),
                                         ("¿Español latino o de España?", "Latino (neutro) por defecto, que llega a la mayoría de hispanohablantes de América y EE. UU. De España si lo pide, con su propio vocabulario."),
                                         ("¿Hace de español a inglés?", "No. Solo trabajo de inglés a español, mi lengua materna."),
                                         ("¿Necesito derechos sobre el video?", "Sí: usted confirma que el contenido es suyo o que tiene derecho a localizarlo. Sin eso no proceso videos.")],
           "docs_h": "Guías y términos", "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)"},
}


# Página propia de los subtítulos (producto aparte en negocio/creem-links.json y gig propio en negocio/TEXTOS-PLATAFORMAS.md).
# Solo hechos de localiza/precios.py, negocio/TERMINOS.md y negocio/CREEM-PRODUCTOS.md.
SUB = {
    "en": {"path": "/spanish-subtitles/", "ol": "Español", "enlace": "Only need subtitles? Native-reviewed Spanish subtitles from US$5 a minute",
           "title": "Spanish subtitles for YouTube videos and courses", "desc": "English-to-Spanish subtitles (SRT/VTT) reviewed by a native speaker with your glossary.",
           "h1": "Spanish subtitles for YouTube videos and courses, reviewed by a native speaker",
           "hero": "If you don't need a Spanish voice, subtitles are the simplest Spanish version of your video. AI drafts the translation; I'm a native Spanish speaker and I review every line with your glossary, so product names, technical terms and function names come out right. You get SRT and VTT files ready to upload.",
           "cta": "Order subtitles for a 10-minute video, US$50", "cta2": "Get a free 1-minute sample",
           "inc_h": "What you get", "inc": ["Spanish subtitle files in SRT and VTT", "Every line reviewed and approved by a native Spanish speaker, using your glossary", "Latin American Spanish by default; Spain Spanish on request", "Your glossary updated with every correction, so the next video starts better"],
           "muestra": "Sample subtitle file from the demo video (VTT)",
           "precio_h": "Prices per finished minute", "cols": ["Client type", "Price per minute"], "filas": [("Creators and courses", "creador"), ("Companies and SaaS", "empresa")],
           "notas": [f"Minimum {MINIMO_MIN} minutes per order.", "The checkout link covers one 10-minute video at the creator rate: US$50.", f"Monthly package (4 videos or more a month): {int(DESCUENTO_PAQUETE * 100)}% off.", f"Standard delivery: 5 business days for up to 20 minutes. Urgent (48 h): +{int(URGENTE * 100)}%."],
           "reglas_h": "Terms in short", "reglas": ["English to Spanish only.", "You confirm you own the video or have the right to translate and publish it in Spanish.", "Corrections at no cost within 7 days of delivery when there is a translation error or the file differs from the approved script.", "Once paid, the Spanish subtitles are yours.", "Source and working files are deleted 30 days after delivery."],
           "doblaje": "Want a Spanish voice too? See Spanish dubbing", "pagar": "Pay with Creem",
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)"},
    "es": {"path": "/es/subtitulos-espanol/", "ol": "English", "enlace": "¿Solo necesita subtítulos? Subtítulos en español revisados por un nativo desde US$5 el minuto",
           "title": "Subtítulos en español para videos de YouTube y cursos", "desc": "Subtítulos de inglés a español (SRT/VTT) revisados por un hispanohablante nativo con su glosario.",
           "h1": "Subtítulos en español para videos de YouTube y cursos, revisados por un nativo",
           "hero": "Si no necesita voz en español, los subtítulos son la versión en español más sencilla de su video. La IA hace el borrador de la traducción; yo soy hispanohablante nativo y reviso cada frase con su glosario, para que los nombres de producto, los términos técnicos y los nombres de funciones salgan bien. Recibe archivos SRT y VTT listos para subir.",
           "cta": "Pida subtítulos para un video de 10 minutos, US$50", "cta2": "Pida una muestra gratis de 1 minuto",
           "inc_h": "Qué recibe", "inc": ["Archivos de subtítulos en español en SRT y VTT", "Cada frase revisada y aprobada por un hispanohablante nativo, con su glosario", "Español latino por defecto; de España si lo pide", "Su glosario actualizado con cada corrección, para que el siguiente video empiece mejor"],
           "muestra": "Archivo de subtítulos de muestra del video demo (VTT)",
           "precio_h": "Precios por minuto terminado", "cols": ["Tipo de cliente", "Precio por minuto"], "filas": [("Creadores y cursos", "creador"), ("Empresas y SaaS", "empresa")],
           "notas": [f"Mínimo {MINIMO_MIN} minutos por pedido.", "El enlace de pago cubre un video de 10 minutos con la tarifa de creadores: US$50.", f"Paquete mensual (4 videos o más al mes): {int(DESCUENTO_PAQUETE * 100)} % de descuento.", f"Entrega normal: 5 días hábiles hasta 20 minutos. Urgente (48 h): +{int(URGENTE * 100)} %."],
           "reglas_h": "Términos en breve", "reglas": ["Solo de inglés a español.", "Usted confirma que el video es suyo o que tiene derecho a traducirlo y publicarlo en español.", "Correcciones sin costo en los 7 días siguientes a la entrega si hay un error de traducción o el archivo no coincide con el guion aprobado.", "Una vez pagados, los subtítulos en español son suyos.", "Los archivos originales y de trabajo se borran 30 días después de la entrega."],
           "doblaje": "¿Quiere también voz en español? Vea el doblaje", "pagar": "Pagar con Creem",
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)"},
}


def creem_url(nombre: str) -> str:
    return next(l["url"] for l in json.loads((ROOT / "negocio" / "creem-links.json").read_text(encoding="utf-8")) if l["nombre"] == nombre)


def head(lang, t, alt=("/spanish-dubbing/", "/es/doblaje/")):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title><meta name="description" content="{E(t["desc"])}"><link rel="canonical" href="{URL}{t["path"]}">
<link rel="alternate" hreflang="en" href="{URL}{alt[0]}"><link rel="alternate" hreflang="es" href="{URL}{alt[1]}"><meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}">
<meta property="og:image" content="{URL}/og.png"><meta name="theme-color" content="#1a1033"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def ondas(t) -> str:
    datos = json.loads((ROOT / "web" / "ondas.json").read_text(encoding="utf-8"))
    filas = ""
    for (pista, _), nombre, clase in zip(VERSIONES, t["ondas"], ("o", "c", "r")):
        barras = "".join(f'<i class="b{round(x * 20)}"></i>' for x in datos[pista])   # clases, no style="": la CSP no permite estilos en línea
        filas += f'<div class="pista {clase}"><span>{E(nombre)}</span><div class="barras">{barras}</div></div>'
    return f'<div class="ondas" aria-hidden="true">{filas}</div>'


def page(lang: str) -> str:
    t, es = T[lang], lang == "es"
    botones = "".join(f'<button type="button" data-version="{p}" data-src="/media/{p}.mp4" data-vtt="/media/{p}.vtt" data-poster="/media/{p}.jpg" data-lang="{l}" data-anuncio="{E(a)}" aria-pressed="{"true" if i == 2 else "false"}">{E(n)}</button>'
                      for i, ((p, l), n, a) in enumerate(zip(VERSIONES, t["cmp_btn"], t["cmp_anuncio"])))
    filas = "".join(f'<tr><th scope="row">{E(NOMBRES[n][lang])}</th><td>US${TARIFAS["creador"][n]}</td><td>US${TARIFAS["empresa"][n]}</td></tr>' for n in NIVELES)
    sel = lambda name, opts: f'<select id="f-{name}" name="{name}" data-etiqueta="{E(t["f"][name])}">' + "".join(f'<option value="{v}">{E(x)}</option>' for v, x in opts) + "</select>"
    form = (f'<label for="f-enlace">{t["f"]["enlace"]}</label><input id="f-enlace" name="enlace" type="url" data-etiqueta="{E(t["f"]["enlace"])}" placeholder="https://">'
            f'<label for="f-minutos">{t["f"]["minutos"]}</label><input id="f-minutos" name="minutos" type="number" min="1" max="600" value="10" inputmode="numeric" data-etiqueta="{E(t["f"]["minutos"])}">'
            f'<label for="f-videos">{t["f"]["videos"]}</label><input id="f-videos" name="videos" type="number" min="1" max="60" value="1" inputmode="numeric" data-etiqueta="{E(t["f"]["videos"])}">'
            f'<label for="f-nivel">{t["f"]["nivel"]}</label>{sel("nivel", [(n, NOMBRES[n][lang]) for n in ("voz", "subtitulos", "voz_mezcla")])}'
            f'<label for="f-cliente">{t["f"]["cliente"]}</label>{sel("cliente", [("creador", t["o"]["creador"]), ("empresa", t["o"]["empresa"])])}'
            f'<label for="f-voz">{t["f"]["voz"]}</label>{sel("voz", [("igual", t["o"]["igual"]), ("masc", t["o"]["masc"]), ("fem", t["o"]["fem"])])}'
            f'<label for="f-variante">{t["f"]["variante"]}</label>{sel("variante", [("latam", t["o"]["latam"]), ("espana", t["o"]["espana"])])}'
            f'<label for="f-urgente">{t["f"]["urgente"]}</label><select id="f-urgente" name="urgente" data-etiqueta="{E(t["f"]["urgente"])}"><option value="no">{E(t["o"]["normal"])}</option><option value="si">{E(t["o"]["urg"])}</option></select>'
            f'<label for="f-glosario" class="ancho">{t["f"]["glosario"]}</label><textarea id="f-glosario" name="glosario" rows="4" class="ancho" data-etiqueta="{E(t["f"]["glosario"])}" placeholder="XLOOKUP = BUSCARX"></textarea>')
    datos = {"TARIFAS": TARIFAS, "MINIMO_MIN": MINIMO_MIN, "DESCUENTO_PAQUETE": DESCUENTO_PAQUETE, "URGENTE": URGENTE, "textos": t["txt"]}
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    docs = "".join(f'<li><a href="/docs/{f}">{E(es_n if es else en_n)}</a></li>' for f, en_n, es_n in DOCS)
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}}
    return head(lang, t) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["ol"]}</a></div>
<div class="hero"><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p>
<p class="acciones"><a class="cta" href="#comparar">{t["cta"]}</a><a class="cta sec" href="{WHOP}">{t["cta2"]}</a></p>{ondas(t)}</div></header>
<main id="main" class="wrap">
<section id="comparar" aria-labelledby="h-cmp"><h2 id="h-cmp">{t["cmp_h"]}</h2><p class="lead">{E(t["cmp_p"])}</p>
<div class="comparador"><div class="versiones" role="group" aria-label="{E(t["cmp_h"])}">{botones}</div>
<video id="comparador-video" controls preload="metadata" playsinline width="1280" height="720" poster="/media/revisado-es.jpg" src="/media/revisado-es.mp4"><track kind="captions" src="/media/revisado-es.vtt" srclang="es" label="{E(t["cmp_btn"][2])}" default></video>
<p id="comparador-estado" class="sr" aria-live="polite"></p></div>
<h3>{t["dif_h"]}</h3><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["dif"])}</ul><p><a href="{CASO}{"/" if es else "/en/"}">{t["caso"]}</a></p></section>
<section aria-labelledby="h-proc"><h2 id="h-proc">{t["proc_h"]}</h2><ol class="pasos">{"".join(f"<li>{E(x)}</li>" for x in t["proc"])}</ol><p>{E(t["plazo"])}</p></section>
<section aria-labelledby="h-precio"><h2 id="h-precio">{t["precio_h"]}</h2><div class="tabla"><table><thead><tr>{"".join(f'<th scope="col">{c}</th>' for c in t["cols"])}</tr></thead><tbody>{filas}</tbody></table></div>
<ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["precio_notas"])}</ul><p><a href="{SUB[lang]["path"]}">{E(SUB[lang]["enlace"])}</a></p></section>
<section id="pedido-h" aria-labelledby="h-ped"><h2 id="h-ped">{t["ped_h"]}</h2><p class="lead">{E(t["ped_p"])}</p>
<form id="pedido" class="pedido">{form}<div class="total ancho"><span>{t["total"]}</span> <b id="pedido-total" aria-live="polite">—</b><p id="pedido-detalle"></p></div><button class="cta" type="submit">{t["ped_btn"]}</button></form>
<script type="application/json" id="datos-precios">{json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")}</script></section>
<section aria-labelledby="h-glo"><h2 id="h-glo">{t["glo_h"]}</h2><p class="lead">{E(t["glo_p"])}</p><h3>{t["voz_h"]}</h3><p class="lead">{E(t["voz_p"])}</p></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-docs"><h2 id="h-docs">{t["docs_h"]}</h2><ul>{docs}</ul><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">15 min</a> · <a href="{WHOP}">{t["cta2"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer><script src="/comparador.js"></script><script src="/pedido.js"></script></body></html>"""


def subtitulos(lang: str) -> str:
    t, es = SUB[lang], lang == "es"
    pago = creem_url("Spanish subtitles · 10-minute video")
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["h1"], "description": t["desc"], "url": URL + t["path"], "serviceType": "English to Spanish subtitling",
          "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL},
          "offers": {"@type": "Offer", "name": "Spanish subtitles · 10-minute video", "price": "50", "priceCurrency": "USD", "url": pago}}
    li = lambda xs: "".join(f"<li>{E(x)}</li>" for x in xs)
    filas = "".join(f'<tr><th scope="row">{E(n)}</th><td>US${TARIFAS[k]["subtitulos"]}</td></tr>' for n, k in t["filas"])
    base = T[lang]["path"]
    otro = SUB["en" if es else "es"]["path"]
    return head(lang, {"title": t["title"], "desc": t["desc"], "path": t["path"]}, (SUB["en"]["path"], SUB["es"]["path"])) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{"Saltar al contenido" if es else "Skip to content"}</a>
<header class="hallmark"><div class="bar"><a class="tag" href="{base}">Jeiperd Solutions</a><a href="{otro}" hreflang="{"en" if es else "es"}" lang="{"en" if es else "es"}">{t["ol"]}</a></div>
<div class="hero"><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p>
<p class="acciones"><a class="cta" href="{E(pago)}" rel="noopener">{E(t["cta"])}</a><a class="cta sec" href="{WHOP}">{t["cta2"]}</a></p></div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-inc"><h2 id="h-inc">{t["inc_h"]}</h2><ul class="note">{li(t["inc"])}</ul><p><a href="/media/revisado-es.vtt">{E(t["muestra"])}</a></p></section>
<section id="comprar" aria-labelledby="h-precio"><h2 id="h-precio">{t["precio_h"]}</h2><div class="tabla"><table><thead><tr>{"".join(f'<th scope="col">{c}</th>' for c in t["cols"])}</tr></thead><tbody>{filas}</tbody></table></div>
<ul class="note">{li(t["notas"])}</ul><p><a href="{E(pago)}" rel="noopener">{E(t["pagar"])}</a></p></section>
<section aria-labelledby="h-reglas"><h2 id="h-reglas">{t["reglas_h"]}</h2><ul class="note">{li(t["reglas"])}</ul><p><a href="{base}">{E(t["doblaje"])}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">15 min</a> · <a href="{REPO}">GitHub</a></p></footer></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("es/doblaje", "spanish-dubbing", "docs", SUB["en"]["path"].strip("/"), SUB["es"]["path"].strip("/")):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    shutil.copytree(ROOT / "web" / "media", SITE / "media")
    for f in ("site.css", "comparador.js", "pedido.js", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    for f, *_ in DOCS:
        shutil.copy(ROOT / "negocio" / f, SITE / "docs" / f)
    if (ROOT / "web" / "og.png").exists():
        shutil.copy(ROOT / "web" / "og.png", SITE / "og.png")
    for lang, rutas in (("en", ("", "spanish-dubbing")), ("es", ("es", "es/doblaje"))):
        for r in rutas:
            (SITE / r / "index.html").write_text(page(lang), encoding="utf-8")
    for l in ("en", "es"):
        (SITE / SUB[l]["path"].strip("/") / "index.html").write_text(subtitulos(l), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/spanish-dubbing/", "/es/doblaje/", SUB["en"]["path"], SUB["es"]["path"])) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import creem  # enlaces de pago de Creem (negocio/creem-links.json)
    print("enlaces de Creem en", creem.inyectar(ROOT), "páginas")
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
