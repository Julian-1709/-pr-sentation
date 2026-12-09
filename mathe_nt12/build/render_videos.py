"""Baut alle Erklaervideos: Folien (Playwright) + Sprache (Piper-Thorsten oder fertige Aufnahmen in audio_el/) + ffmpeg.

Aufruf: python3 render_videos.py [video-id ...]   |   python3 render_videos.py --export [datei.json]
"""
import json, os, re, subprocess, sys, wave, shutil

from videos_inhalt import VIDEOS

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, "..", "videos")
WORK = os.environ.get("VIDEO_WORK", "/tmp/claude-0/s/511485605580/scratchpad/videowork")
PIPER_MODEL = os.environ.get("PIPER_MODEL", os.path.join(HERE, "voices", "de-thorsten-low.onnx"))
LENGTH = float(os.environ.get("LENGTH", "1.05"))  # >1 = langsamer, deutlicher
PAUSE = 0.7  # Sekunden Stille nach jedem Schritt

BUCHSTABEN = {"b": "be", "c": "ze", "d": "de", "f": "eff", "g": "ge", "h": "ha", "k": "ka",
              "n": "en", "p": "pe", "q": "ku", "r": "er", "t": "te", "x": "iks", "X": "iks",
              "y": "üpsilon", "T": "te", "E": "e", "R": "er"}
WOERTER = {"Bernoulli": "Bernulli", "Flowtrail": "Flohträil", "Bikepark": "Baikpark",
           "Mitternachtsformel": "Mitternachts-Formel", "Tafelwerk": "Tafel-Werk",
           "Lottoformel": "Lotto-Formel", "Trefferwahrscheinlichkeit": "Treffer-Wahrscheinlichkeit"}


def sprechtext(t):
    for a, b in WOERTER.items():
        t = t.replace(a, b)
    t = re.sub(r"(?<![\wäöüÄÖÜß])([bcdfghknpqrtxXyTER])(?![\wäöüÄÖÜß])", lambda m: BUCHSTABEN[m.group(1)], t)
    return t


_VOICE = None


def _piper():
    """Laedt die maennliche neuronale Stimme (Piper, Thorsten) einmalig."""
    global _VOICE
    if _VOICE is None:
        import unicodedata
        import piper_tts.phonemize_espeak as pe
        from piper_tts import PiperVoice
        # Die Thorsten-Stimme kennt nur das zusammengesetzte "ç" (ich-Laut); Piper zerlegt es sonst
        # per NFD in c + Cedille und der ch-Laut ginge verloren.
        class _U:
            @staticmethod
            def normalize(form, s):
                return unicodedata.normalize("NFC", s)
        pe.unicodedata = _U
        _VOICE = PiperVoice.load(PIPER_MODEL)
    return _VOICE


# Optional: fertige Sprachaufnahmen (z. B. ElevenLabs-Stimme "Felix Brandt") verwenden.
# Liegt in audio_el/ eine Datei <sha1 des Sprechtexts>.mp3, wird sie statt Piper benutzt.
EL_DIR = os.environ.get("EL_DIR", os.path.join(HERE, "audio_el"))


def el_key(text):
    import hashlib
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:16]


def tts(text, out):
    mp3 = os.path.join(EL_DIR, el_key(text) + ".mp3")
    if os.path.exists(mp3):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-ac", "1", "-ar", "44100", out], check=True)
        with wave.open(out) as w:
            return w.getnframes() / w.getframerate()
    from piper_tts import SynthesisConfig
    cfg = SynthesisConfig(length_scale=LENGTH, noise_scale=0.5, noise_w_scale=0.6, sentence_silence=0.28)
    with wave.open(out, "wb") as w:
        _piper().synthesize_wav(sprechtext(text), w, syn_config=cfg)
    with wave.open(out) as w:
        return w.getnframes() / w.getframerate()


def frames_fuer(v, vdir):
    kicker = f"Video {int(v['id'])} von {len(VIDEOS)}"
    frames, says = [], []
    frames.append({"kind": "title", "farbe": v["farbe"], "kicker": kicker, "titel": v["titel"],
                   "aufgaben": v["aufgaben"], "out": os.path.join(vdir, "f000.png")})
    says.append(f"Hallo! {kicker}. In diesem Video geht es um das Thema: {v['titel'].replace('′', ' Strich').replace('″', ' zwei Strich').replace('‑', ' ')}. "
                f"Zuerst erkläre ich dir das Thema von Grund auf, mit einem einfachen Beispiel. Danach lösen wir Schritt für Schritt die {v['aufgaben'].replace('11.1', 'elf Punkt eins').replace('11.2', 'elf Punkt zwei').replace('11.3', 'elf Punkt drei')} aus der gemischten Übung.")
    total = sum(len(f["schritte"]) for f in v["folien"])
    n = 0
    for fi, fol in enumerate(v["folien"]):
        items, img = [], None
        for st in fol["schritte"]:
            n += 1
            if st["img"]:
                img = st["img"]
            if st["add"]:
                items.append(st["add"])
            frames.append({"kind": "slide", "farbe": v["farbe"], "folie": fol["titel"],
                           "nr": f"{fi + 1} / {len(v['folien'])}", "video": f"{kicker}: {v['titel']}",
                           "progress": n / total, "items": list(items), "img": img,
                           "out": os.path.join(vdir, f"f{len(frames):03d}.png")})
            says.append(st["say"])
    return frames, says


def build(v):
    vdir = os.path.join(WORK, v["id"])
    shutil.rmtree(vdir, ignore_errors=True)
    os.makedirs(vdir)
    frames, says = frames_fuer(v, vdir)
    fj = os.path.join(vdir, "frames.json")
    json.dump(frames, open(fj, "w"), ensure_ascii=False)
    subprocess.run(["node", os.path.join(HERE, "shots.js"), fj], check=True, cwd=HERE)
    segs = []
    for i, (fr, say) in enumerate(zip(frames, says)):
        wav = os.path.join(vdir, f"a{i:03d}.wav")
        dur = tts(say, wav) + PAUSE + (0.5 if i == 0 else 0)
        seg = os.path.join(vdir, f"s{i:03d}.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "25", "-i", fr["out"],
                        "-i", wav, "-filter_complex", f"[1:a]aresample=44100,apad[a]", "-map", "0:v", "-map", "[a]",
                        "-t", f"{dur:.2f}", "-c:v", "libx264", "-preset", "medium", "-tune", "stillimage",
                        "-pix_fmt", "yuv420p", "-r", "25", "-c:a", "aac", "-b:a", "96k", "-ac", "1", seg], check=True)
        segs.append(seg)
    lst = os.path.join(vdir, "list.txt")
    open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
    os.makedirs(OUTDIR, exist_ok=True)
    out = os.path.join(OUTDIR, v["file"] + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-c", "copy", "-movflags", "+faststart", out], check=True)
    # Sprechtext als Untertitel-Datei (SRT) mitliefern
    t = 0.0
    srt = []
    for i, (fr, say) in enumerate(zip(frames, says)):
        with wave.open(os.path.join(vdir, f"a{i:03d}.wav")) as w:
            d = w.getnframes() / w.getframerate()
        dur = d + PAUSE + (0.5 if i == 0 else 0)
        def ts(x):
            h, r = divmod(x, 3600); m, s = divmod(r, 60)
            return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
        srt.append(f"{i + 1}\n{ts(t)} --> {ts(t + d)}\n{say}\n")
        t += dur
    open(os.path.join(OUTDIR, v["file"] + ".srt"), "w").write("\n".join(srt))
    print(f"{v['file']}: {len(frames)} Schritte, {t / 60:.1f} min")


def export_texte(path):
    """Schreibt alle Sprechtexte mit Dateinamen (fuer die Aufnahme mit einer anderen Stimme)."""
    rows = []
    for v in VIDEOS:
        _, says = frames_fuer(v, "/tmp")
        rows += [{"video": v["id"], "datei": el_key(t) + ".mp3", "text": t} for t in says]
    json.dump(rows, open(path, "w"), ensure_ascii=False, indent=1)
    print(len(rows), "Texte,", sum(len(r["text"]) for r in rows), "Zeichen ->", path)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--export"]:
        export_texte(sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "sprechtexte.json"))
        sys.exit()
    ids = sys.argv[1:]
    for v in VIDEOS:
        if not ids or v["id"] in ids:
            build(v)
