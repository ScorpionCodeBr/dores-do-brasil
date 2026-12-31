#!/usr/bin/env python3
"""Build the trilingual GitHub Pages site for Dores do Brasil.

Reads content/<lang>.json (pt, en, es) and writes:
  index.html            (redirect to pt/)
  <lang>/index.html     (the 9 problems as cards)
  <lang>/<slug>.html    (one page per problem)

Static only, no tracking. Design: white / deep near-black, deep-blue
accent with a brass rule. Large readable type.
"""

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ["pt", "en", "es"]
LANG_NAMES = {"pt": "Português", "en": "English", "es": "Español"}

CSS = """
:root{
  --ink:#101418; --paper:#ffffff; --muted:#4a5560;
  --accent:#14467c; --brass:#b08d2f; --line:#d9dee4;
  --card:#f6f8fa;
}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);
  font-family:Georgia,'Times New Roman',serif;
  font-size:20px;line-height:1.6}
.wrap{max-width:1020px;margin:0 auto;padding:0 20px 64px}
header{border-bottom:3px solid var(--brass);padding:28px 0 18px;margin-bottom:8px}
.brand{font-size:.82em;letter-spacing:.18em;text-transform:uppercase;color:var(--accent);font-weight:bold}
h1{font-size:2.1em;line-height:1.15;margin:.25em 0 .3em}
h2{font-size:1.35em;margin:1.4em 0 .4em;color:var(--ink)}
.tagline{font-size:1.12em;color:var(--muted);max-width:44em}
.langs{font-size:.85em;margin-top:10px}
.langs a{color:var(--accent);margin-right:14px}
.intro{max-width:44em}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:18px;margin-top:26px}
.card{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--accent);
  padding:18px 20px;border-radius:6px}
.card h3{margin:.1em 0 .35em;font-size:1.12em;line-height:1.3}
.card h3 a{color:var(--ink);text-decoration:none}
.card h3 a:hover{text-decoration:underline}
.card .num{font-size:1.25em;font-weight:bold;color:var(--accent);line-height:1.35}
.card p{margin:.5em 0 0;color:var(--muted);font-size:.92em}
.card .go{display:inline-block;margin-top:12px;color:var(--accent);font-weight:bold}
.headline{font-size:1.5em;font-weight:bold;color:var(--accent);line-height:1.3;margin:.2em 0 .6em}
.ev{border-left:4px solid var(--brass);padding:6px 0 6px 16px;margin:14px 0}
.ev .t{font-size:1.05em}
.ev .s{color:var(--muted);font-size:.85em;text-transform:uppercase;letter-spacing:.06em}
.note{color:var(--muted);font-size:.88em;font-style:italic}
.not{background:#fdf3f3;border:1px solid #e5c4c4;padding:4px 20px 14px;border-radius:6px}
.proj{background:var(--ink);color:#f2f4f6;padding:8px 26px 24px;border-radius:8px;margin-top:30px}
.proj h2{color:#fff}
.proj .meta{color:#c8d2dc}
.proj .btns{margin-top:16px}
.btn{display:inline-block;background:var(--brass);color:#101418;font-weight:bold;
  padding:12px 22px;border-radius:6px;text-decoration:none;margin:0 12px 10px 0;font-size:.95em}
.btn.ghost{background:transparent;color:#fff;border:2px solid #fff}
.back{display:inline-block;margin:22px 0 0;color:var(--accent);font-weight:bold}
.closing{border-top:3px solid var(--brass);margin-top:44px;padding-top:8px;max-width:44em}
footer{border-top:1px solid var(--line);margin-top:48px;padding-top:14px;color:var(--muted);font-size:.85em}
a:focus{outline:3px solid var(--brass);outline-offset:2px}
@media (max-width:640px){body{font-size:18px}h1{font-size:1.7em}}
"""


def esc(s):
    return html.escape(str(s), quote=True)


def lang_links(current, prefix):
    parts = []
    for lang in LANGS:
        href = f"{prefix}{lang}/"
        if lang == current:
            parts.append(f"<strong>{LANG_NAMES[lang]}</strong>")
        else:
            parts.append(f'<a href="{href}">{LANG_NAMES[lang]}</a>')
    return " &middot; ".join(parts)


def page(lang_data, title, body, prefix="../"):
    lang = lang_data["lang"]
    return f"""<!DOCTYPE html>
<html lang="{esc(lang_data['html_lang'])}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<header>
<div class="brand">{esc(lang_data['title'])}</div>
<div class="langs">{lang_links(lang, prefix)}</div>
</header>
{body}
<footer>{esc(lang_data['footer'])}</footer>
</div>
</body>
</html>
"""


def index_body(d):
    cards = []
    for p in d["problems"]:
        cards.append(f"""<div class="card">
<h3><a href="{esc(p['slug'])}.html">{esc(p['name'])}</a></h3>
<div class="num">{esc(p['headline'])}</div>
<p>{esc(p['project']['name'])} &middot; {esc(p['project']['ruler'])} {esc(d['ruler_label'])}</p>
<a class="go" href="{esc(p['slug'])}.html">{esc(p['project']['name'])} &rarr;</a>
</div>""")
    return f"""<h1>{esc(d['title'])}</h1>
<p class="tagline">{esc(d['tagline'])}</p>
<p class="intro">{esc(d['intro'])}</p>
<div class="grid">
{''.join(cards)}
</div>
<div class="closing">
<h2>{esc(d['closing_title'])}</h2>
<p>{esc(d['closing'])}</p>
</div>"""


def problem_body(d, p):
    ev = []
    for e in p["evidence"]:
        ev.append(f"""<div class="ev"><div class="t">{esc(e['text'])}</div><div class="s">{esc(e['source'])}</div></div>""")
    proj = p["project"]
    return f"""<a class="back" href="index.html">{esc(d['back'])}</a>
<h1>{esc(p['name'])}</h1>
<div class="headline">{esc(p['headline'])}</div>
<h2>{esc(d['h_pain'])}</h2>
<p>{esc(p['pain'])}</p>
<h2>{esc(d['h_evidence'])}</h2>
{''.join(ev)}
<p class="note">{esc(d['reported_note'])}</p>
<h2>{esc(d['h_solves'])}</h2>
<p>{esc(p['solves'])}</p>
<h2>{esc(d['h_not'])}</h2>
<div class="not"><p>{esc(p['not'])}</p></div>
<div class="proj">
<h2>{esc(d['h_project'])}: {esc(proj['name'])}</h2>
<p>{esc(proj['desc'])}</p>
<p class="meta">{esc(proj['ruler'])} {esc(d['ruler_label'])} &middot; {proj['tests']} {esc(d['tests_label'])}</p>
<div class="btns">
<a class="btn" href="{esc(proj['site'])}">{esc(d['visit_site'])}</a>
<a class="btn ghost" href="{esc(proj['repo'])}">{esc(d['view_code'])}</a>
</div>
</div>
<a class="back" href="index.html">{esc(d['back'])}</a>"""


ROOT_INDEX = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Dores do Brasil</title>
<meta http-equiv="refresh" content="0; url=pt/">
<link rel="canonical" href="pt/">
</head>
<body>
<p><a href="pt/">Português</a> &middot; <a href="en/">English</a> &middot; <a href="es/">Español</a></p>
</body>
</html>
"""


def main():
    for lang in LANGS:
        data = json.loads((ROOT / "content" / f"{lang}.json").read_text(encoding="utf-8"))
        out = ROOT / lang
        out.mkdir(exist_ok=True)
        (out / "index.html").write_text(
            page(data, data["title"], index_body(data), prefix="../"), encoding="utf-8")
        for p in data["problems"]:
            (out / f"{p['slug']}.html").write_text(
                page(data, f"{p['name']} — {data['title']}", problem_body(data, p), prefix="../"),
                encoding="utf-8")
    (ROOT / "index.html").write_text(ROOT_INDEX, encoding="utf-8")
    print("built:", ", ".join(LANGS))


if __name__ == "__main__":
    main()
