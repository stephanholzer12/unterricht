"""Leere Gerüst-Seiten für künftige Einheiten bauen: python3 werkzeug/geruest.py

Für jeden Eintrag in einheiten.json mit "geruest": true entsteht <ordner>/aufgaben.html mit Titel,
Klasse, Themenblock und (falls eingetragen, Feld "buch") den Schulbuchseiten – sonst nichts.
Die Einträge tragen "versteckt": true, die Klassenseiten zeigen sie also nicht.

Wird die Einheit gebaut: aufgaben.html durch die echte Seite ersetzen (gleicher Link) und in
einheiten.json "geruest" und "buch" löschen, "kapitel" auf das Buchkapitel setzen, Fahrplan usw. ergänzen.
Seiten ohne die Marke »bhak-geruest« werden nie überschrieben. Kein KEY, keine Eingaben, kein Speicher.
"""
import base64, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARKE = 'name="bhak-geruest"'
esc = html.escape

VORLAGE = """<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="bhak-neues-design" content="1">
<meta name="bhak-geruest" content="1">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#123B33">
<title>{titel} · {fach} {klasse}</title>
<link rel="stylesheet" href="../../schriften/schriften.css">
<style>
:root {{ --bg: #EEF3E4; --card: #FFFFFF; --ink: #1F2A1C; --muted: #5E6652; --brand: #123B33; --line: #D3DCC2; color-scheme: light dark; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #10180F; --card: #1B261A; --ink: #EEF3E4; --muted: #B9C4AA; --line: #3B4A2F; }} }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--bg); color: var(--ink); font: 18px/1.5 "Source Sans 3", Calibri, sans-serif; }}
header {{ background: var(--brand); color: #fff; }}
header div {{ max-width: 720px; margin: 0 auto; padding: 14px 16px; display: flex; align-items: center; gap: 12px; font-weight: 700; }}
header img {{ width: 40px; height: auto; }}
main {{ max-width: 720px; margin: 0 auto; padding: 20px 16px; }}
section {{ background: var(--card); border: 1px solid var(--line); border-radius: 14px; padding: 20px 18px; }}
h1 {{ font: 700 30px/1.15 "Source Serif 4", Cambria, serif; margin: 4px 0 12px; overflow-wrap: anywhere; hyphens: auto; }}
p {{ margin: 8px 0; }}
.klein {{ color: var(--muted); }}
a {{ display: inline-flex; align-items: center; min-height: 48px; margin-top: 10px; padding: 8px 18px; border-radius: 10px; background: var(--brand); color: #fff; border: 1.5px solid var(--line); font-weight: 700; text-decoration: none; }}
a:focus-visible {{ outline: 3px solid #2E7D8C; outline-offset: 2px; }}
</style>
</head>
<body>
<header><div><img alt="BHAK Wappen" src="data:image/png;base64,{logo}"><span>{fach} {klasse}</span></div></header>
<main><section>
{block}<h1>{titel}</h1>
<p>Diese Einheit ist noch in Vorbereitung. Aufgaben und Theorie kommen später dazu.</p>
{buch}<a href="../index.html">Zu deiner Klassenseite</a>
</section></main>
</body>
</html>
"""


def seite(e, logo):
    block = re.sub(r"^[A-Z]\s+", "", e.get("block") or "")
    return VORLAGE.format(titel=esc(e["titel"]), fach=esc(e["fach"]), klasse=esc(e["klasse"]), logo=logo,
                          block=f'<p class="klein">{esc(block)}</p>\n' if block else "",
                          buch=f'<p class="klein">Im Schulbuch: {esc(e["buch"])}</p>\n' if e.get("buch") else "")


def main():
    logo = base64.b64encode(open(os.path.join(ROOT, "werkzeug", "logo.png"), "rb").read()).decode()
    n = 0
    for e in json.load(open(os.path.join(ROOT, "werkzeug", "einheiten.json"), encoding="utf-8")):
        if not e.get("geruest"):
            continue
        p = os.path.join(ROOT, e["ordner"], "aufgaben.html")
        if os.path.exists(p) and MARKE not in open(p, encoding="utf-8").read():
            sys.exit(f'{e["ordner"]}: enthält schon eine echte Seite – "geruest" in einheiten.json löschen.')
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(seite(e, logo))
        n += 1
    print(f"{n} Gerüst-Seiten gebaut.")


if __name__ == "__main__":
    main()
