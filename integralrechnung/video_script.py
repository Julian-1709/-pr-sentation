# Szenen fürs Erklärvideo: Folieninhalt (HTML mit KaTeX) + Sprechtext (Jakob fragt, Felix erklärt)
import json

S = []
def scene(title, body, jakob, felix):
    S.append(dict(title=title, body=body, jakob=jakob, felix=felix))

scene("Integralrechnung – von 0 an",
 """<div class="big">Stammfunktion · unbestimmtes Integral · bestimmtes Integral · Flächen</div>
 <ul class="road"><li>Grundidee</li><li>Stammfunktion bilden</li><li>+C &amp; unbestimmtes Integral</li><li>Bestimmtes Integral</li><li>Flächen berechnen</li><li>Anwendung &amp; Fehler</li></ul>""",
 "Hey Felix! Wir schreiben bald Mathe, Thema Integralrechnung, und ehrlich gesagt verstehe ich da nur Bahnhof. Kannst du mir das von ganz vorne erklären?",
 "Klar, Jakob, das kriegen wir hin. Wir gehen das Schritt für Schritt durch: Zuerst die Grundidee, dann wie man eine Stammfunktion bildet. Danach schauen wir uns das unbestimmte und das bestimmte Integral an, und am Ende berechnen wir damit Flächen, zum Beispiel für eine Garagenauffahrt. Und das Beste: Wenn du ableiten kannst, kannst du auch integrieren. Denn Integrieren ist eigentlich nur Ableiten rückwärts.")

scene("1 · Die Grundidee",
 """<div class="flow"><span class="bx g">F(x)</span><span class="arr">→ ableiten →</span><span class="bx b">f(x)</span><span class="arr">→ ableiten →</span><span class="bx">f′(x)</span></div>
 <div class="flow"><span class="bx g">F(x)</span><span class="arr g">← integrieren ←</span><span class="bx b">f(x)</span></div>
 <table><tr><td>$F$</td><td>Stammfunktion</td><td><b>Fläche</b></td></tr><tr><td>$f$</td><td>Ausgangsfunktion</td><td><b>y-Wert</b></td></tr><tr><td>$f'$</td><td>1. Ableitung</td><td><b>Steigung</b></td></tr><tr><td>$f''$</td><td>2. Ableitung</td><td><b>Krümmung</b></td></tr></table>""",
 "Ableiten rückwärts? Was heißt das genau?",
 "Beim Ableiten machst du aus f die Ableitung f-Strich. Beim Integrieren gehst du den Weg zurück: Du suchst eine Funktion groß F, die abgeleitet genau f ergibt. Dieses groß F heißt Stammfunktion. Merk dir dazu die Reihenfolge: Die Stammfunktion groß F hat mit der Fläche zu tun, f liefert den y-Wert, f-Strich die Steigung und f-zwei-Strich die Krümmung. Von oben nach unten wird also immer einmal mehr abgeleitet.")

scene("2 · Was ist eine Stammfunktion?",
 """<div class="merke">$F$ heißt <b>Stammfunktion</b> von $f$, wenn gilt: &nbsp;$F'(x)=f(x)$</div>
 <p>Ist $F(x)=\\tfrac13x^3+2x^2+9x-9$ eine Stammfunktion von $f(x)=x^2+4x+9$?</p>
 <p>$F'(x)=\\tfrac13\\cdot3x^2+2\\cdot2x+9=x^2+4x+9=f(x)$ &nbsp;✓</p>
 <div class="tipp">Prüfen = $F$ ableiten und mit $f$ vergleichen</div>""",
 "Und wie checke ich, ob etwas eine Stammfunktion ist?",
 "Ganz einfach: Du leitest groß F ab und schaust, ob genau klein f herauskommt. Beispiel vom Arbeitsblatt: groß F von x gleich ein Drittel x hoch drei, plus zwei x Quadrat, plus neun x, minus neun. Ableiten: Ein Drittel mal drei ist eins, also x Quadrat. Zwei mal zwei x gibt vier x. Neun x wird zu neun, und die minus neun fällt weg. Ergebnis: x Quadrat plus vier x plus neun. Das ist genau klein f. Also ist groß F eine Stammfunktion.")

scene("3 · Stammfunktion bilden – die Potenzregel",
 """<div class="merke big">$k\\cdot x^n \\;\\longrightarrow\\; k\\cdot\\dfrac{1}{n+1}\\,x^{n+1}$</div>
 <p>① Hochzahl <b>+1</b> &nbsp; ② durch die <b>neue</b> Hochzahl teilen &nbsp; ③ Faktor bleibt stehen</p>
 <p>$f(x)=x^3+3x^2-\\tfrac12x^1+5x^0$</p>
 <p>$F(x)=\\tfrac14x^4+3\\cdot\\tfrac13x^3-\\tfrac12\\cdot\\tfrac12x^2+5x$</p>
 <p>$F(x)=\\tfrac14x^4+x^3-\\tfrac14x^2+5x$</p>""",
 "Okay, aber wie komme ich selbst auf so ein groß F?",
 "Dafür gibt es die Potenzregel. Bei jedem Summanden machst du drei Dinge: Erstens die Hochzahl um eins erhöhen. Zweitens durch die neue Hochzahl teilen. Drittens bleibt die Zahl davor einfach stehen. Ein Trick vorher: Schreib alles als Potenz. Ein einfaches x ist x hoch eins, und eine Zahl wie fünf ist fünf mal x hoch null. Beispiel: x hoch drei wird zu ein Viertel x hoch vier. Drei x Quadrat wird zu drei mal ein Drittel x hoch drei, also x hoch drei. Minus ein halb x wird zu minus ein Viertel x Quadrat. Und fünf wird zu fünf x. Zum Schluss immer die Probe durch Ableiten.")

scene("4 · Integrationskonstante & unbestimmtes Integral",
 """<p>$F_1(x)=\\tfrac1{12}x^4-\\tfrac43x^3\\,\\mathbf{+1}$ &nbsp;und&nbsp; $F_2(x)=\\tfrac1{12}x^4-\\tfrac43x^3\\,\\mathbf{-20}$ &nbsp;→ beide abgeleitet: $\\tfrac13x^3-4x^2$</p>
 <div class="merke big">$\\displaystyle\\int f(x)\\,dx = F(x)+C$</div>
 <p>$\\displaystyle\\int(-3x^2+2{,}5x-9)\\,dx=-x^3+1{,}25x^2-9x+C$</p>
 <div class="tipp">Nach dem Integrieren: $\\int$ und $dx$ weg, $+C$ dran!</div>""",
 "Moment, gibt es dann nur eine einzige Stammfunktion?",
 "Nein, unendlich viele! Schau: Eine Zahl am Ende fällt beim Ableiten ja weg. Ob da plus eins oder minus zwanzig steht, die Ableitung ist dieselbe. Deshalb hängen wir eine Integrationskonstante plus C an. Grafisch sind diese Stammfunktionen nur nach oben oder unten verschoben. Die Menge aller Stammfunktionen nennt man unbestimmtes Integral. Man schreibt: Integralzeichen, dann der Funktionsterm, und am Schluss d x. Wichtig: Sobald du integriert hast, verschwinden Integralzeichen und d x, und du schreibst plus C dazu.")

scene("5 · Stammfunktion durch einen Punkt",
 """<p>Gesucht: Stammfunktion von $f(x)=x^2+4x$ durch $P(-1\\,|\\,1)$</p>
 <p>① $F(x)=\\tfrac13x^3+2x^2+C$</p>
 <p>② $F(-1)=-\\tfrac13+2+C=1$</p>
 <p>③ $C=-\\tfrac23$ &nbsp;⟹&nbsp; <b>$F(x)=\\tfrac13x^3+2x^2-\\tfrac23$</b></p>""",
 "Und wenn in der Aufgabe steht, der Graph soll durch einen bestimmten Punkt gehen?",
 "Dann suchst du genau das eine passende C. Erst bildest du die Stammfunktion mit plus C. Dann setzt du den Punkt ein: x-Wert in groß F, und das muss den y-Wert ergeben. Beim Beispiel x Quadrat plus vier x mit dem Punkt minus eins und eins: groß F von minus eins ist minus ein Drittel plus zwei plus C, und das soll eins sein. Also ist C gleich minus zwei Drittel. Das setzt du ein, fertig.")

scene("6 · Das bestimmte Integral",
 """<div class="merke big">$\\displaystyle\\int_a^b f(x)\\,dx=\\Big[F(x)\\Big]_a^b=F(b)-F(a)$</div>
 <p>$a$ = Untergrenze &nbsp;·&nbsp; $b$ = Obergrenze &nbsp;·&nbsp; Ergebnis ist eine <b>Zahl</b></p>
 <p>$\\displaystyle\\int_1^3 2x\\,dx=\\big[x^2\\big]_1^3=9-1=8$</p>
 <div class="tipp">„Obere Grenze einsetzen MINUS untere Grenze einsetzen“ – kein $+C$ nötig</div>""",
 "Jetzt hab ich noch so ein Integral mit Zahlen oben und unten gesehen. Was ist das?",
 "Das ist das bestimmte Integral. Die Zahlen heißen Grenzen: a unten ist die Untergrenze, b oben die Obergrenze. Das Ergebnis ist diesmal keine Funktion, sondern eine Zahl. So gehst du vor: Stammfunktion bilden und in eckige Klammern mit den Grenzen schreiben. Dann obere Grenze einsetzen, minus untere Grenze einsetzen. Beispiel: Integral von eins bis drei von zwei x. Stammfunktion ist x Quadrat. Drei Quadrat ist neun, minus eins Quadrat ist eins, ergibt acht. Und das C brauchst du hier nicht, weil es sich beim Abziehen sowieso aufhebt.")

scene("7 · Fläche über der x-Achse",
 """<div class="row"><div>
 <p>$f(x)=-\\tfrac12x^2+x+\\tfrac32$</p>
 <p>① Nullstellen (Mitternachtsformel): $x_1=-1,\\ x_2=3$</p>
 <p>② $\\displaystyle A=\\int_{-1}^{3}f(x)\\,dx=\\Big[-\\tfrac16x^3+\\tfrac12x^2+\\tfrac32x\\Big]_{-1}^{3}$</p>
 <p>③ $=4{,}5-\\big(-\\tfrac56\\big)\\approx \\mathbf{5{,}33\\ FE}$</p></div>
 <div class="plot" data-plot="oben"></div></div>""",
 "Und was hat das jetzt mit Flächen zu tun?",
 "Ganz viel! Das bestimmte Integral berechnet die Fläche zwischen Graph und x-Achse. Beispiel: eine nach unten geöffnete Parabel. Zuerst brauchst du die Grenzen, und das sind die Nullstellen. Mit der Mitternachtsformel bekommst du minus eins und drei. Die kleinere Zahl kommt unten hin, die größere oben. Dann Stammfunktion bilden, drei einsetzen, das ergibt vier Komma fünf. Minus groß F von minus eins, das ist minus fünf Sechstel. Achtung, Minus mal Minus wird Plus. Ergebnis: ungefähr fünf Komma drei drei Flächeneinheiten.")

scene("8 · Fläche unter der x-Achse",
 """<div class="row"><div>
 <p>$f(x)=\\tfrac12x^2-x-\\tfrac32$ &nbsp; (Nullstellen $-1$ und $3$)</p>
 <p>$\\displaystyle\\int_{-1}^{3}f(x)\\,dx\\approx-5{,}33$ &nbsp; ← negativ!</p>
 <div class="merke">$\\displaystyle A=\\left|\\int_{-1}^{3}f(x)\\,dx\\right|=5{,}33\\ \\text{FE}$</div>
 <p>oder Grenzen tauschen: $\\displaystyle\\int_{3}^{-1}f(x)\\,dx\\approx5{,}33$</p></div>
 <div class="plot" data-plot="unten"></div></div>""",
 "Und wenn der Graph unter der x-Achse liegt?",
 "Dann kommt beim Integral eine negative Zahl heraus, hier minus fünf Komma drei drei. Eine Fläche kann aber nicht negativ sein. Deshalb nimmst du den Betrag, also die Zahl ohne Minus: fünf Komma drei drei Flächeneinheiten. Alternativ kannst du die Grenzen vertauschen, das dreht das Vorzeichen um. Und ein Profi-Tipp: Liegt ein Teil der Fläche oberhalb und ein Teil unterhalb, musst du an der Nullstelle aufteilen und die Teile einzeln berechnen. Sonst heben sie sich gegenseitig auf.")

scene("9 · Anwendung: Garagenauffahrt",
 """<div class="row"><div>
 <p><b>Entwurf 2:</b> $g(x)=\\tfrac18x$ → Dreieck: $A=\\tfrac12\\cdot6\\cdot\\tfrac68=2{,}25$ FE</p>
 <p><b>Entwurf 1:</b> $f(x)=-\\tfrac1{150}x^3+\\tfrac3{50}x^2$ → Kurve → Integral nötig:</p>
 <p>$\\displaystyle A=\\int_0^6 f(x)\\,dx = \\;?$</p>
 <div class="tipp">Volumen = Fläche × Breite (3 m) → m³</div></div>
 <div class="plot" data-plot="garage"></div></div>""",
 "Wofür braucht man das im echten Leben?",
 "Zum Beispiel im Architekturbüro. Eine drei Meter breite Garagenauffahrt soll aufgeschüttet werden, und es gibt zwei Entwürfe. Entwurf zwei ist eine Gerade, da reicht die Dreiecksformel: ein halb mal sechs mal sechs Achtel, also zwei Komma zwei fünf Flächeneinheiten. Entwurf eins ist eine Kurve. Da funktioniert keine Dreiecksformel, du brauchst das Integral von null bis sechs. Und um das Material in Kubikmetern zu bekommen, rechnest du die Fläche mal die Breite von drei Metern. Welcher Entwurf gewinnt? Das rechnest du selbst auf deinem Lernzettel aus.")

scene("10 · Typische Fehler & Zusammenfassung",
 """<ul class="err"><li>Durch die <b>alte</b> statt die <b>neue</b> Hochzahl geteilt</li><li>Konstante vergessen: $5\\to5x$, nicht $0$</li><li>$+C$ beim unbestimmten Integral vergessen</li><li>Klammer bei $F(b)-F(a)$ vergessen</li><li>Negative Fläche angegeben → Betrag!</li></ul>
 <div class="merke">① Hochzahl +1, durch neue Hochzahl &nbsp; ② Unbestimmt: $+C$ · Bestimmt: oben minus unten &nbsp; ③ Fläche immer positiv</div>""",
 "Super, ich glaube, jetzt hab ich's. Worauf muss ich in der Prüfung aufpassen?",
 "Die häufigsten Fehler: durch die alte statt durch die neue Hochzahl teilen. Konstanten vergessen, denn fünf wird beim Integrieren zu fünf x, nicht zu null. Das plus C beim unbestimmten Integral vergessen. Die Klammer bei minus groß F von a vergessen. Und eine negative Fläche hinschreiben. Wenn du dir drei Sätze merkst, bist du sicher: Erstens, Hochzahl plus eins und durch die neue Hochzahl teilen. Zweitens, unbestimmt plus C, bestimmt obere minus untere Grenze. Drittens, Flächen sind immer positiv. Jetzt schnapp dir den Lernzettel und rechne die Übungsaufgaben. Viel Erfolg!")

json.dump(S, open('scenes.json', 'w'), ensure_ascii=False, indent=1)
print(len(S), sum(len(s['jakob'])+len(s['felix']) for s in S), 'Zeichen')
