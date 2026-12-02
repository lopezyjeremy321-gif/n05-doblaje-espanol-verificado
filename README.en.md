# N5 · English → Spanish dubbing and subtitles, reviewed by a native speaker

Spanish versions for creators, courses and SaaS: AI drafts, then Jeremy, a native Spanish speaker, approves every line with the client's glossary before recording. Delivers an audio track for YouTube multi-language audio (-14 LUFS), subtitles and Spanish metadata. **English to Spanish only.**

Page: https://n05-doblaje-espanol-verificado.vercel.app/spanish-dubbing/ · Español: https://n05-doblaje-espanol-verificado.vercel.app/es/doblaje/

> **The demo is ours:** the Excel tutorial and the "Spreadsheet Shortcuts" channel are fictitious, made in PP5 with synthetic voices.

## What's inside
- **Header with the real waveform** of the three tracks.
- **Comparator:** one player, three versions of the same minute (original, unreviewed AI, reviewed). Switching keeps the second, keeps playing and swaps the captions.
- **Order form with instant quote**, opening an email with the order (nothing sent to a server).
- **Internal cost calculator** (`scripts/costo_interno.py`): APIs + review minutes at a target rate → margin per level.
- **Business kit** (`negocio/`): EN/ES terms, voice consent, YouTube upload guide, glossary template, Upwork/Contra/Fiverr/Whop copy, outreach drafts, CRM, Creem products.

## Measured results (`verificacion/resultados.json`)
| Check | Result |
|---|---|
| Comparator in the browser: play, jump to second 9, switch to "unreviewed AI" | switches track, stays at 11.5 s and playing, new captions shown |
| Quote on the page (12 min, voice + mix, company, 4 videos/month, urgent) | US$2,808 = Python |
| JS quote = Python in 7 cases | yes |
| Accessibility (axe, EN and ES, light and dark) | 0 violations |
| Mobile 390 px, no horizontal scroll | yes |
| Tests | 7/7 OK |

Author: Jeremy López · Jeiperd Solutions · MIT License
