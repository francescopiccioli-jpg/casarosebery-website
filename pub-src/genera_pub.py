#!/usr/bin/env python3
"""Genera pub.html: il menu del Pub, raggiungibile solo dal QR code (indirizzo breve /pub).
Non è linkata da nessuna pagina, non è nella sitemap e chiede ai motori di ricerca di non indicizzarla.
Fonte: pub-src/pub.json. Prezzi: compilare i campi vuoti (terzo elemento di ogni voce, "prezzo" dei componi).
Sezione dolci: mettere "pubblica": true quando le voci sono definite.
Rilanciare dopo ogni modifica:  python3 pub-src/genera_pub.py"""
import json
from html import escape as e
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
d = json.loads((RADICE / "pub-src" / "pub.json").read_text(encoding="utf-8"))

def voce(n, desc, prezzo=""):
    return ('<li class="piatto"><div class="riga"><h4>%s</h4>%s%s</div>%s</li>' % (
        e(n), '<span class="punti"></span>' if prezzo else '',
        '<span class="prezzo">%s</span>' % e(prezzo) if prezzo else '',
        '<p class="desc">%s</p>' % e(desc) if desc else ''))

sezioni = list(d["sezioni"])
dolci = d.get("dolci") or {}
if dolci.get("pubblica") and dolci.get("voci"):
    sezioni.append({"id": "dolci", "titolo": dolci.get("titolo", "Dolci"), "voci": dolci["voci"]})

navigazione = [(s["id"], s["titolo"]) for s in sezioni[:3]] + [(c["id"], c["titolo"].replace("Componi il tuo ", "Componi ").replace("Componi le tue ", "Componi ")) for c in d["componi"]] + [(s["id"], s["titolo"]) for s in sezioni[3:]]

corpo = []
for s in sezioni[:3]:
    corpo.append('<section class="sez" id="%s"><h2>%s</h2><ul class="lista">%s</ul></section>' % (
        s["id"], e(s["titolo"]), "".join(voce(*(v + [""])[:3]) for v in s["voci"])))
for c in d["componi"]:
    gruppi = "".join('<div class="gruppo"><h5>%s</h5><p>%s</p></div>' % (e(g[0]), e(g[1])) for g in c["gruppi"])
    corpo.append('<section class="sez" id="%s"><div class="percorso"><h3>%s</h3>%s%s%s</div></section>' % (
        c["id"], e(c["titolo"]),
        '<p class="pp">%s</p>' % e(c["prezzo"]) if c.get("prezzo") else '',
        '<p class="intro">%s</p>' % e(c["intro"]) if c.get("intro") else '', gruppi))
for s in sezioni[3:]:
    corpo.append('<section class="sez" id="%s"><h2>%s</h2><ul class="lista">%s</ul></section>' % (
        s["id"], e(s["titolo"]), "".join(voce(*(v + [""])[:3]) for v in s["voci"])))

nav = "".join('<a href="#%s">%s</a>' % (i, e(t)) for i, t in navigazione)
nota = '<p class="nota-prezzi">%s</p>' % e(d["nota_prezzi"]) if d.get("nota_prezzi") else ''

HTML = """<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITOLO__ — Casa Rosebery</title>
<meta name="description" content="Il menu del Pub di Casa Rosebery, Posillipo.">
<meta name="robots" content="noindex, nofollow">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,600;1,400&family=Inter:wght@300;400;500&display=swap" rel="stylesheet">
<style>
:root { --nero:#0e0d0a; --oro:#b8923a; --oro-lt:#d4aa5a; --crema:#faf8f3; --sabbia:#e8e0d0; --text:#1a1208; --muted:#5d5446; }
* { box-sizing:border-box; margin:0; padding:0; }
html { scroll-behavior:smooth; }
body { font-family:'Inter',sans-serif; font-weight:300; background:var(--crema); color:var(--text); line-height:1.6; }
a { color:inherit; }
.top { background:var(--nero); color:#fff; text-align:center; padding:26px 20px 30px; }
.top img { height:64px; width:auto; }
.top .eyebrow { display:block; color:var(--oro-lt); font-size:10px; letter-spacing:4px; text-transform:uppercase; margin-top:14px; }
.top h1 { font-family:'Cormorant Garamond',serif; font-weight:400; font-size:34px; margin-top:6px; }
nav { position:sticky; top:0; z-index:5; background:var(--nero); border-top:1px solid rgba(184,146,58,.35); overflow-x:auto; white-space:nowrap; -webkit-overflow-scrolling:touch; scrollbar-width:none; }
nav::-webkit-scrollbar { display:none; }
nav a { display:inline-block; padding:13px 16px; font-size:11px; letter-spacing:2px; text-transform:uppercase; color:rgba(255,255,255,.8); text-decoration:none; }
nav a:active, nav a:focus-visible { color:var(--oro-lt); }
main { max-width:720px; margin:0 auto; padding:0 18px 40px; }
.sez { padding-top:42px; scroll-margin-top:48px; }
.sez h2 { font-family:'Cormorant Garamond',serif; font-weight:400; font-size:32px; text-align:center; }
.sez h2::after { content:''; display:block; width:40px; height:1px; background:var(--oro); margin:12px auto 0; }
.lista { list-style:none; margin-top:18px; }
.piatto { padding:14px 0; border-bottom:1px solid var(--sabbia); }
.riga { display:flex; align-items:baseline; gap:10px; }
.riga h4 { font-family:'Cormorant Garamond',serif; font-weight:600; font-size:20px; line-height:1.25; }
.punti { flex:1; border-bottom:1px dotted #c9bfa9; transform:translateY(-4px); }
.prezzo { font-size:14px; font-weight:500; white-space:nowrap; }
.desc { font-size:13.5px; color:var(--muted); margin-top:3px; }
.percorso { background:var(--nero); color:#fff; padding:28px 22px; border:1px solid rgba(184,146,58,.35); }
.percorso h3 { font-family:'Cormorant Garamond',serif; font-weight:400; font-style:italic; font-size:30px; color:var(--oro-lt); text-align:center; }
.pp { text-align:center; font-size:20px; margin-top:4px; }
.intro { text-align:center; color:rgba(255,255,255,.7); font-size:13.5px; margin-top:10px; }
.gruppo { margin-top:18px; padding-top:16px; border-top:1px solid rgba(255,255,255,.1); }
.gruppo h5 { font-size:10px; font-weight:500; letter-spacing:2px; text-transform:uppercase; color:var(--oro-lt); }
.gruppo p { font-size:14px; color:rgba(255,255,255,.85); margin-top:4px; }
.nota-prezzi { text-align:center; font-size:12px; color:var(--muted); margin-top:30px; }
footer { text-align:center; font-size:11px; color:var(--muted); padding:10px 20px 40px; max-width:520px; margin:0 auto; }
</style>
</head>
<body>
<header class="top">
  <img src="/logo-chiaro.png" alt="Casa Rosebery">
  <span class="eyebrow">Casa Rosebery</span>
  <h1>__TITOLO__</h1>
</header>
<nav aria-label="Sezioni del menu">__NAV__</nav>
<main>
__CORPO__
__NOTA__
</main>
<footer>Per qualsiasi allergia o intolleranza chiedi al nostro personale prima di ordinare.</footer>
<script src="/js/analytics.js" defer></script>
</body>
</html>
"""

out = (HTML.replace("__TITOLO__", e(d["titolo"])).replace("__NAV__", nav)
       .replace("__CORPO__", "\n".join(corpo)).replace("__NOTA__", nota))
(RADICE / "pub.html").write_text(out, encoding="utf-8")
print("pub.html generato:", sum(len(s["voci"]) for s in sezioni), "voci,", len(d["componi"]), "sezioni componi")
