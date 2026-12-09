# Mathe NT12 – Lernpaket Analysis & Stochastik

Alles zur „Gemischten Übung Analysis & Stochastik“:

| Datei | Inhalt |
|---|---|
| `Lernzettel_Analysis_Stochastik.pdf` | **Lernskript** (20 Seiten A4): jedes Thema von Grund auf erklärt – Grundlagen, „Das musst du verstehen“, Warum-Kästen, Rezepte, alle Testaufgaben Schritt für Schritt vorgerechnet, typische Fehler, eigene Übungsaufgaben mit Lösung, Checkliste |
| `Loesungen_erklaert.pdf` | Alle Lösungen des Lösungsblatts Schritt für Schritt erklärt (12 Seiten): wie jedes Ergebnis zustande kommt, jede Rechnung ausgeschrieben |
| `Spickzettel_Kurzfassung.pdf` | Kompakte Wiederholung (9 Seiten): Tabellen, Rezepte, Lösungen auf einen Blick |
| `probetest.html` | **Probetest** zum Ankreuzen/Zahl eintippen (39 Aufgaben, 45 Punkte) mit Korrektur per Klick, Notenpunkten und Lösungsweg |
| `videos/Video_1_f_fstrich_f2strich.mp4` | Zusammenhang der Graphen von f, f′, f″ (Aufgaben 1, 2) |
| `videos/Video_2_Randextrema_Wertemenge.mp4` | Randextrema, Wertemenge, stärkste Abnahme (Aufgabe 3) |
| `videos/Video_3_Steckbriefaufgaben.mp4` | Steckbriefaufgaben + Flowtrail im Sachzusammenhang (Aufgaben 4–6) |
| `videos/Video_4_Optimierung.mp4` | Optimierung / Extremwertaufgaben (Aufgaben 7–9) |
| `videos/Video_5_Baumdiagramm_Pfadregeln.mp4` | Baumdiagramm & Pfadregeln, ohne Hilfsmittel (Aufgabe 10) |
| `videos/Video_6_Bernoulli_Kette_Tafelwerk.mp4` | Bernoulli-Kette, Binomialverteilung, Tafelwerk (Aufgaben 11.1, 11.2) |
| `videos/Video_7_Bernoulli_oder_nicht.mp4` | Bernoulli-Kette – oder doch nicht? (Aufgaben 11.3, 12) |
| | Jedes Video: erst **Erklärteil** (Grundidee, Warum, einfaches Beispiel zum Mitrechnen), dann die Testaufgaben Schritt für Schritt |
| `videos/*.srt` | Untertitel (Sprechertext) zu jedem Video |
| `build/build_artifact.py` | erzeugt `web/` = Web-Version (alle Videos + Lernzettel auf einer Seite, auch als claude.ai-Artifact veröffentlicht) |

**Lernreihenfolge:** Kapitel im Lernskript lesen (oder Video schauen) → Musterbeispiel mitrechnen → Übung lösen → die Aufgabe im Test ohne Lösung selbst rechnen → mit dem Lernzettel vergleichen.

## Neu bauen
```
cd build && npm install katex@0.16
python3 graphs.py                         # Grafiken
node pdf.js lernskript.html ../Lernzettel_Analysis_Stochastik.pdf
node pdf.js lernzettel.html ../Spickzettel_Kurzfassung.pdf
node pdf.js loesungen_erklaert.html ../Loesungen_erklaert.pdf
python3 render_videos.py                  # Videos (Stimme: Piper „Thorsten“ in build/voices, CC0; braucht piper-tts, ffmpeg, Playwright)
python3 render_videos.py --export         # alle Sprechtexte -> build/sprechtexte.json (Dateiname je Text)
```

**Andere Stimme (z. B. ElevenLabs „Felix Brandt“):** Für jeden Eintrag in `build/sprechtexte.json` die Aufnahme als
`build/audio_el/<datei>.mp3` ablegen und `python3 render_videos.py` erneut ausführen – vorhandene Aufnahmen
werden automatisch statt der Computerstimme verwendet (fehlende Texte spricht weiter Thorsten).

```bash
python3 build_artifact.py                 # Web-Version
```
