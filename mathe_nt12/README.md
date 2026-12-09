# Mathe NT12 – Lernpaket Analysis & Stochastik

Alles zur „Gemischten Übung Analysis & Stochastik“:

| Datei | Inhalt |
|---|---|
| `Lernzettel_Analysis_Stochastik.pdf` | Kompletter Lernzettel (A4, druckbar): Rezepte, Übersetzungstabellen, typische Fallen, alle Lösungen |
| `videos/Video_1_f_fstrich_f2strich.mp4` | Zusammenhang der Graphen von f, f′, f″ (Aufgaben 1, 2) |
| `videos/Video_2_Randextrema_Wertemenge.mp4` | Randextrema, Wertemenge, stärkste Abnahme (Aufgabe 3) |
| `videos/Video_3_Steckbriefaufgaben.mp4` | Steckbriefaufgaben + Flowtrail im Sachzusammenhang (Aufgaben 4–6) |
| `videos/Video_4_Optimierung.mp4` | Optimierung / Extremwertaufgaben (Aufgaben 7–9) |
| `videos/Video_5_Baumdiagramm_Pfadregeln.mp4` | Baumdiagramm & Pfadregeln, ohne Hilfsmittel (Aufgabe 10) |
| `videos/Video_6_Bernoulli_Kette_Tafelwerk.mp4` | Bernoulli-Kette, Binomialverteilung, Tafelwerk (Aufgaben 11.1, 11.2) |
| `videos/Video_7_Bernoulli_oder_nicht.mp4` | Bernoulli-Kette – oder doch nicht? (Aufgaben 11.3, 12) |
| `videos/*.srt` | Untertitel (Sprechertext) zu jedem Video |
| `build/build_artifact.py` | erzeugt `web/` = Web-Version (alle Videos + Lernzettel auf einer Seite, auch als claude.ai-Artifact veröffentlicht) |

**Lernreihenfolge:** Video schauen → passenden Abschnitt im Lernzettel lesen → die Aufgabe im Test ohne Lösung selbst rechnen → mit dem Lernzettel vergleichen.

## Neu bauen
```
cd build && npm install katex@0.16
python3 graphs.py                         # Grafiken
node pdf.js lernzettel.html ../Lernzettel_Analysis_Stochastik.pdf
python3 render_videos.py                  # Videos (Stimme: Piper „Thorsten“ in build/voices, CC0; braucht piper-tts, ffmpeg, Playwright)
python3 build_artifact.py                 # Web-Version
```
