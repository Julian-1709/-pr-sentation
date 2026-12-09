"""Baut die Web-Version (Lernpaket): Videos mit Untertiteln + Lernzettel auf einer Seite."""
import os, re, shutil, subprocess

from videos_inhalt import VIDEOS

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "web")
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(os.path.join(OUT, "img")); os.makedirs(os.path.join(OUT, "v"))
K = os.path.join(HERE, "node_modules", "katex", "dist")
os.makedirs(os.path.join(OUT, "katex", "contrib"))
for f in ("katex.min.css", "katex.min.js", "contrib/auto-render.min.js"):
    shutil.copy(os.path.join(K, f), os.path.join(OUT, "katex", f))
shutil.copytree(os.path.join(K, "fonts"), os.path.join(OUT, "katex", "fonts"), ignore=shutil.ignore_patterns("*.ttf", "*.woff"))

for f in os.listdir(os.path.join(HERE, "img")):
    shutil.copy(os.path.join(HERE, "img", f), os.path.join(OUT, "img", f))

def srt2vtt(src, dst):
    t = open(src, encoding="utf-8").read()
    t = re.sub(r"(\d\d:\d\d:\d\d),(\d\d\d)", r"\1.\2", t)
    open(dst, "w", encoding="utf-8").write("WEBVTT\n\n" + t)

cards = []
for v in VIDEOS:
    mp4 = os.path.join(HERE, "..", "videos", v["file"] + ".mp4")
    if not os.path.exists(mp4):
        continue
    shutil.copy(mp4, os.path.join(OUT, "v", v["file"] + ".mp4"))
    srt2vtt(os.path.join(HERE, "..", "videos", v["file"] + ".srt"), os.path.join(OUT, "v", v["file"] + ".vtt"))
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4]))
    cls = "sto" if v["farbe"] == "sto" else "ana"
    cards.append(f'''<article class="vid {cls}" id="video-{int(v["id"])}">
  <video controls preload="metadata" playsinline src="v/{v["file"]}.mp4">
    <track kind="subtitles" srclang="de" label="Deutsch" src="v/{v["file"]}.vtt" default>
  </video>
  <div class="vmeta"><span class="vnr">Video {int(v["id"])}</span><h3>{v["titel"]}</h3>
  <p>{v["aufgaben"]} · {int(dur // 60)}:{int(dur % 60):02d} min</p></div>
</article>''')

src = open(os.path.join(HERE, "lernskript.html"), encoding="utf-8").read()
body = src.split("<body>", 1)[1].split("<script>\nrenderMathInElement", 1)[0]
body = re.sub(r"<h1>.*?</h1>", "", body, count=1, flags=re.S)
body = re.sub(r'<p class="note" style="font-size:10.5pt">.*?</p>', "", body, count=1, flags=re.S)
body = re.sub(r"<footer>.*?</footer>", "", body, flags=re.S)

style = re.search(r"<style>(.*?)</style>", src, re.S).group(1)
style = re.sub(r"@page \{[^}]*\}", "", style)
style = style.replace("font-size: 10.3pt;", "font-size: 16.5px;").replace("font-size: 9.6pt;", "font-size: 15px;").replace("font-size: 9.3pt;", "font-size: 14.5px;").replace("font-size: 9pt;", "font-size: 15px;")
style = style.replace("font-size: 8.4pt;", "font-size: 14px;").replace("font-size: 8pt;", "font-size: 13px;")

html = f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lernpaket Analysis &amp; Stochastik</title>
<meta name="claude:search" content="Lernpaket für die Mathe-Übung Analysis und Stochastik (NT12): sieben Erklärvideos mit Untertiteln und ein vollständiger Lernzettel. Themen: f, f′, f″, Randextrema, Steckbriefaufgaben, Optimierung, Baumdiagramm, Bernoulli-Kette und Binomialverteilung. Aufgebaut wie ein Spickzettel mit Video-Playlist oben.">
<link rel="stylesheet" href="katex/katex.min.css">
<style>
/* VOICE: ruhiger, klarer Lernzettel wie ein gutes Schulbuch
   IDEA: Playlist + Spickzettel eines Mathe-Kurses
   PICTURE: die Videos selbst, groß, oben
   COLOUR and TYPE: Blau = Analysis, Grün = Stochastik, Orange = Lösungen; DejaVu/Inter
   LAYOUT: Kopf, Video-Raster, Sprungleiste, Lernzettel einspaltig, max. 1100px */
{style}
:root {{ color-scheme: light; }}
body {{ background: #fbfcfe; }}
html {{ scroll-padding-top: 64px; scroll-behavior: smooth; }}
.wrap {{ max-width: 1100px; margin: 0 auto; padding: 0 max(4vw, 14px) 60px; }}
header.hero {{ background: var(--f); color: #fff; padding: 34px max(4vw,14px) 30px; }}
header.hero h1 {{ color: #fff; font-size: clamp(28px, 4vw, 44px); line-height: 1.08; margin: 0 0 8px; max-width: 1100px; margin-inline: auto; }}
header.hero p {{ margin: 0 auto; max-width: 1100px; opacity: .9; }}
.vgrid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 320px), 1fr)); gap: 18px; margin: 24px 0 10px; }}
.vid {{ background: #fff; border: 1px solid #dfe5ee; border-radius: 12px; overflow: hidden; }}
.vid video {{ width: 100%; display: block; aspect-ratio: 16/9; background: #111; }}
.vmeta {{ padding: 10px 14px 12px; border-top: 4px solid var(--f); }}
.vid.sto .vmeta {{ border-color: var(--f2); }}
.vmeta h3 {{ margin: 2px 0 4px; font-size: 17px; color: var(--ink); }}
.vmeta p {{ margin: 0; color: var(--mut); font-size: 14px; }}
.vnr {{ font-size: 13px; color: var(--mut); }}
.hinweis {{ color: var(--mut); font-size: 14px; }}
nav.scroll {{ display: flex; gap: 8px; overflow-x: auto; padding: 12px 0; position: sticky; top: 0; background: #fbfcfe; z-index: 5; border-bottom: 1px solid #e3e8ef; }}
nav.scroll a {{ flex: none; text-decoration: none; color: var(--f); border: 1px solid #cfd9e6; border-radius: 20px; padding: 6px 12px; font-size: 14px; }}
img.r {{ max-width: 46%; }}\nh2 {{ margin-top: 28px; }}
@media (max-width: 700px) {{ img.r {{ max-width: 100% !important; }} .cols img, img.r {{ float: none !important; width: 100% !important; margin: 6px 0 !important; }} table {{ font-size: 13px; }} }}
.katex-display {{ overflow-x: auto; overflow-y: hidden; }}
</style></head>
<body>
<header class="hero"><h1>Analysis &amp; Stochastik – dein Lernpaket</h1>
<p>7 Erklärvideos zu allen Themen der Gemischten Übung, darunter das komplette Lernskript: jedes Thema von Grund auf erklärt, mit Rezepten, Musterbeispielen, typischen Fehlern und Übungen mit Lösungen.</p></header>
<div class="wrap">
<h2>Erklärvideos</h2>
<p class="hinweis">Jedes Video erklärt zuerst das Thema mit einem einfachen Beispiel und löst dann die Testaufgaben. Sprecher: männliche Computerstimme (Thorsten). Untertitel sind eingeschaltet (über das Menü im Player abschaltbar). Reihenfolge = Reihenfolge im Test.</p>
<div class="vgrid">
{"".join(cards)}
</div>
<nav class="scroll">
<a href="#k0">0 Grundlagen</a><a href="#k1">1 f, f′, f″</a><a href="#k2">2 Randextrema</a><a href="#k3">3 Steckbrief</a><a href="#k4">4 Sachzusammenhang</a>
<a href="#k5">5 Optimierung</a><a href="#k6">6 Baumdiagramm</a><a href="#k7">7 Bernoulli</a><a href="#k8">8 Bernoulli oder nicht?</a>
</nav>
{body}
</div>
<script src="katex/katex.min.js"></script>
<script src="katex/contrib/auto-render.min.js"></script>
<script>{{
  renderMathInElement(document.body, {{ delimiters: [{{left: "$$", right: "$$", display: true}}, {{left: "$", right: "$", display: false}}], throwOnError: false }});
}}</script>
</body></html>'''

# Kapitel-Anker setzen
for i in range(0, 9):
    html = re.sub(rf'<h2( class="[^"]*")?>{i} ·', lambda m: f'<h2{m.group(1) or ""} id="k{i}">{i} ·', html, count=1)
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(html)
print("Web-Version gebaut:", len(cards), "Videos")
