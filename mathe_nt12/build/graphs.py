"""Erzeugt alle Grafiken (SVG) fuer Lernzettel und Videos."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from math import comb

OUT = os.path.join(os.path.dirname(__file__), "img")
os.makedirs(OUT, exist_ok=True)

CF, CF1, CF2 = "#1f5fa8", "#d9730d", "#2e8b57"   # f, f', f''
GREY = "#888888"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 12,
    "axes.spines.top": False, "axes.spines.right": False,
    "svg.fonttype": "path",
})


def axes(ax, xlim, ylim, xt=1, yt=1):
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.spines["left"].set_position("zero"); ax.spines["bottom"].set_position("zero")
    ax.set_xticks([t for t in np.arange(np.ceil(xlim[0]), xlim[1] + 1e-9, xt) if abs(t) > 1e-9])
    ax.set_yticks([t for t in np.arange(np.ceil(ylim[0]), ylim[1] + 1e-9, yt) if abs(t) > 1e-9])
    ax.grid(True, color="#e6e6e6", lw=0.8)
    ax.set_axisbelow(True)
    ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False, ms=5)
    ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False, ms=5)


def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".svg"), bbox_inches="tight", transparent=True)
    plt.close(fig)


# ---------- Aufgabe 1 ----------
f1 = lambda x: x**4 / 8 - x**3 + 9 / 4 * x**2 - 2
f1p = lambda x: 0.5 * x * (x - 3) ** 2
f1pp = lambda x: 1.5 * x**2 - 6 * x + 4.5

x = np.linspace(-1.2, 5.2, 600)
# a) nur f'
fig, ax = plt.subplots(figsize=(5.2, 4))
axes(ax, (-1.2, 5.2), (-2.4, 4.6))
ax.plot(x, f1p(x), color=CF1, lw=2.6)
ax.text(3.7, 3.6, "$G_{f'}$", color=CF1, fontsize=15)
save(fig, "a1_fstrich")

# b) f' und f''
fig, ax = plt.subplots(figsize=(5.2, 4))
axes(ax, (-1.2, 5.2), (-2.4, 4.6))
ax.plot(x, f1p(x), color=CF1, lw=2.6, label="$f'$")
ax.plot(x, f1pp(x), color=CF2, lw=2.2, ls="--", label="$f''$")
ax.legend(loc="upper left", frameon=False)
save(fig, "a1_fstrich_f2strich")

# c) drei Graphen untereinander
fig, axs = plt.subplots(3, 1, figsize=(6.2, 8.2), sharex=True)
specs = [(f1, CF, "$f$", (-2.6, 4.2)), (f1p, CF1, "$f'$", (-2.4, 4.2)), (f1pp, CF2, "$f''$", (-2.4, 4.2))]
for a, (fn, c, lab, yl) in zip(axs, specs):
    axes(a, (-1.2, 5.2), yl, 1, 2)
    a.plot(x, fn(x), color=c, lw=2.5)
    a.text(-1.05, yl[1] - 1.0, lab, color=c, fontsize=17)
    for xv in (0, 1, 3):
        a.axvline(xv, color=GREY, ls=":", lw=1.2)
axs[0].plot([0], [f1(0)], "o", color=CF); axs[0].annotate("TP", (0, -2), (0.25, -2.4), color=CF)
axs[0].plot([1], [f1(1)], "s", color=CF); axs[0].annotate("WP", (1, f1(1)), (1.15, f1(1) - 0.9), color=CF)
axs[0].plot([3], [f1(3)], "D", color=CF); axs[0].annotate("TEP", (3, f1(3)), (3.15, f1(3) - 1.0), color=CF)
axs[1].plot([0, 3], [0, 0], "o", color=CF1); axs[1].plot([1], [2], "s", color=CF1)
axs[2].plot([1, 3], [0, 0], "o", color=CF2)
fig.tight_layout()
save(fig, "a1_drei_graphen")

# d) f mit Tiefpunkt -2
fig, ax = plt.subplots(figsize=(5.2, 4))
axes(ax, (-1.2, 5.2), (-2.4, 4.6))
ax.plot(x, f1(x), color=CF, lw=2.6)
ax.plot([0], [-2], "o", color=CF); ax.text(0.15, -2.35, "T(0|−2)", color=CF)
ax.plot([3], [f1(3)], "D", color=CF); ax.text(3.1, f1(3) - 0.6, "Terrassenpunkt", color=CF, fontsize=10)
ax.plot([1], [f1(1)], "s", color=CF); ax.text(1.15, f1(1) - 0.5, "WP", color=CF, fontsize=10)
ax.text(4.2, 3.6, "$G_f$", color=CF, fontsize=15)
save(fig, "a1_f")

# ---------- Aufgabe 2 ----------
f2 = lambda x: x**4 / 8 - x**2 + 1
f2p = lambda x: x**3 / 2 - 2 * x
f2pp = lambda x: 1.5 * x**2 - 2
x2 = np.linspace(-3.3, 3.3, 600)
fig, ax = plt.subplots(figsize=(5.6, 4.4))
axes(ax, (-3.3, 3.3), (-2.4, 3.4))
ax.plot(x2, f2(x2), color=CF, lw=2.6)
ax.text(2.55, 2.6, "$G_f$", color=CF, fontsize=15)
save(fig, "a2_f")

fig, ax = plt.subplots(figsize=(5.6, 4.4))
axes(ax, (-3.3, 3.3), (-2.4, 3.4))
ax.plot(x2, f2(x2), color=CF, lw=2.6, label="$f$")
ax.plot(x2, f2p(x2), color=CF1, lw=2.2, ls="--", label="$f'$")
ax.plot(x2, f2pp(x2), color=CF2, lw=2.2, ls=":", label="$f''$")
xt = np.linspace(0.2, 1.8, 10)
ax.plot(xt, f2(1) + f2p(1) * (xt - 1), color="k", lw=1.4)
ax.plot([1], [f2(1)], "ko", ms=4)
ax.legend(loc="upper center", frameon=False, ncol=3)
save(fig, "a2_alle")

# Tangente / Steigungsdreieck
fig, ax = plt.subplots(figsize=(5.6, 4.4))
axes(ax, (-1, 3.3), (-2.4, 2.4))
xx = np.linspace(-1, 3.3, 400)
ax.plot(xx, f2(xx), color=CF, lw=2.6)
xt = np.linspace(-0.2, 2.2, 10)
ax.plot(xt, f2(1) + f2p(1) * (xt - 1), color="k", lw=1.6)
ax.plot([1], [f2(1)], "ko", ms=5)
ax.plot([0, 1, 1], [f2(1) + 1.5, f2(1) + 1.5, f2(1)], color=CF1, lw=2)
ax.text(0.25, f2(1) + 1.65, "Δx = 1", color=CF1)
ax.text(1.08, f2(1) + 0.6, "Δy ≈ −1,5", color=CF1)
ax.text(1.4, 1.6, "$f'(1)≈\\frac{-1{,}5}{1}=-1{,}5$", fontsize=13)
save(fig, "a2_tangente")

# ---------- Aufgabe 3 ----------
g = lambda x: 0.03 * x**4 - 0.08 * x**3 - 0.9 * x**2
gp = lambda x: 0.12 * x**3 - 0.24 * x**2 - 1.8 * x
xg = np.linspace(-1, 6, 600)
fig, ax = plt.subplots(figsize=(5.8, 4.8))
axes(ax, (-1.5, 6.6), (-15, 3), 1, 2)
ax.plot(xg, g(xg), color=CF, lw=2.6)
xt = np.linspace(1.2, 4.9, 10)
ax.plot(xt, -4.32 * xt + 5.13, color=CF1, lw=1.8, ls="--")
ax.plot([-1], [g(-1)], "o", color=CF, ms=7)
ax.plot([6], [g(6)], "o", mfc="white", mec=CF, ms=7, mew=2)
ax.plot([0, 5, 3], [0, -13.75, g(3)], "o", color="k", ms=4)
ax.text(-1.45, -2.6, "Rand-TP\n(−1|−0,79)", fontsize=9)
ax.text(0.25, 1.0, "HP (0|0)", fontsize=9)
ax.text(3.6, -14.8, "TP (5|−13,75)", fontsize=9)
ax.text(3.2, -7.4, "WP: stärkste Abnahme\n$g'(3)=-4{,}32$", fontsize=9, color=CF1)
ax.text(5.4, -9.6, "offen:\n(6|−10,8)", fontsize=9)
save(fig, "a3_g")

# ---------- Aufgabe 6 (Flowtrail) ----------
h = lambda x: x**3 / 4 - 9 / 4 * x**2 + 15 / 4 * x + 8
xh = np.linspace(0, 6, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
axes(ax, (-0.3, 6.5), (0, 11), 1, 2)
ax.fill_between(xh, 0, h(xh), color="#dfeaf7")
ax.plot(xh, h(xh), color=CF, lw=2.8)
pts = [(0, 8, "Start (0|8)\nRand-TP"), (1, 9.75, "Kuppe HP (1|9,75)"), (3, 5.75, "WP (3|5,75)\nsteilstes Gefälle"),
       (5, 1.75, "Senke TP (5|1,75)"), (6, 3.5, "Rand-HP\n(6|3,5)")]
offs = [(0.12, -1.6), (0.15, 0.35), (0.2, 0.4), (-0.6, -1.3), (-0.95, 0.6)]
for (px, py, t), (dx, dy) in zip(pts, offs):
    ax.plot([px], [py], "o", color="k", ms=4)
    ax.text(px + dx, py + dy, t, fontsize=9)
ax.set_xlabel("x in 10 m", loc="right"); ax.set_ylabel("h in m", loc="top")
save(fig, "a6_trail")

# ---------- Aufgabe 7 (Becken) ----------
V = lambda x: 3 * x - x**3 / 4
xv = np.linspace(0, 3.5, 400)
xd = np.linspace(1, 2.6, 200)
fig, ax = plt.subplots(figsize=(5.8, 4))
axes(ax, (-0.1, 3.6), (0, 4.8), 0.5, 1)
ax.plot(xv, V(xv), color="#bbbbbb", lw=1.5, ls="--")
ax.plot(xd, V(xd), color=CF, lw=3)
xr = np.linspace(2.5, 2.6, 50)
ax.plot(xr, V(xr), color=CF1, lw=6)
ax.plot([2], [4], "o", color=CF); ax.text(1.75, 4.25, "HP (2|4)", color=CF)
ax.plot([1, 2.6], [V(1), V(2.6)], "o", color=CF)
ax.text(0.45, V(1) + 0.15, "V(1)=2,75", fontsize=10)
ax.text(2.7, V(2.6) + 0.25, "V(2,6)≈3,41", fontsize=10)
ax.text(2.75, 2.2, "D = [2,5; 2,6]:\nRandmaximum\nbei x = 2,5", fontsize=9, color=CF1)
ax.set_xlabel("x in m", loc="right"); ax.set_ylabel("V in m³", loc="top")
save(fig, "a7_volumen")

# ---------- Skizzen Geometrie ----------
fig, axs = plt.subplots(1, 3, figsize=(10, 3.2))
# Quader offen
a = axs[0]
a.add_patch(plt.Polygon([[0, 0], [2, 0], [2, 1.2], [0, 1.2]], fill=True, fc="#dfeaf7", ec=CF, lw=2))
a.add_patch(plt.Polygon([[2, 0], [2.8, 0.6], [2.8, 1.8], [2, 1.2]], fill=True, fc="#c9dcf2", ec=CF, lw=2))
a.plot([0, 0.8, 2.8], [1.2, 1.8, 1.8], color=CF, lw=2)
a.plot([0, 0.8, 0.8], [0, 0.6, 1.8], color=CF, lw=1, ls="--")
a.plot([0.8, 2.8], [0.6, 0.6], color=CF, lw=1, ls="--")
a.text(0.9, -0.3, "x"); a.text(2.5, 0.15, "x"); a.text(-0.3, 0.55, "h")
a.set_title("Becken: Boden + 4 Wände", fontsize=11)
# Zylinder mit Kegel
a = axs[1]
a.add_patch(plt.Polygon([[0, 0], [2, 0], [2, 2], [0, 2]], fc="#dddddd", ec="k", lw=1.5))
a.add_patch(plt.Polygon([[0, 2], [2, 2], [1, 0]], fc="white", ec="k", lw=1.5))
a.plot([1, 1], [0, 2], "k--", lw=1); a.annotate("", (2, 2.2), (1, 2.2), arrowprops=dict(arrowstyle="<->"))
a.text(1.45, 2.3, "r"); a.text(2.1, 1, "h")
a.set_title("Zylinder minus Kegel", fontsize=11)
# Haus Stirnseite
a = axs[2]
a.add_patch(plt.Polygon([[0, 0], [2, 0], [2, 1], [1, 2], [0, 1]], fc="#dfeaf7", ec=CF, lw=2))
a.plot([0, 2], [1, 1], color=CF, ls="--", lw=1); a.plot([1, 1], [1, 2], color=CF, ls=":", lw=1)
a.text(0.95, -0.3, "x"); a.text(-0.3, 0.45, "y"); a.text(1.05, 1.4, "x/2")
a.set_title("Haus: Rechteck + Dreieck", fontsize=11)
for a in axs:
    a.set_aspect("equal"); a.axis("off"); a.set_xlim(-0.5, 3); a.set_ylim(-0.5, 2.6)
save(fig, "geo_skizzen")

# ---------- Baumdiagramm ----------
def tree(name, ohne=True):
    fig, ax = plt.subplots(figsize=(8.2, 5.4))
    ax.axis("off")
    def node(xp, yp, lab):
        c = "#2e8b57" if lab == "G" else "#b03a2e"
        ax.text(xp, yp, lab, ha="center", va="center", fontsize=14, color="white", fontweight="bold",
                bbox=dict(boxstyle="circle,pad=0.3", fc=c, ec="none"))
    def edge(x0, y0, x1, y1, t):
        ax.plot([x0 + 0.15, x1 - 0.18], [y0, y1], color="#555", lw=1.3)
        ax.text((x0 + x1) / 2, (y0 + y1) / 2 + (0.18 if y1 > y0 else -0.32), t, ha="center", fontsize=11)
    ax.plot([0], [0], "ko", ms=5)
    # (g gezogen, n gezogen) -> Wahrscheinlichkeit
    def p(g, n, nxt):
        rest_g, rest_n, tot = 4 - g, 6 - n, 10 - g - n
        if not ohne:
            rest_g, rest_n, tot = 4, 6, 10
        num = rest_g if nxt == "G" else rest_n
        return f"{num}/{tot}"
    ys1 = {"G": 2.4, "N": -2.4}
    for l1 in "GN":
        y1 = ys1[l1]; edge(0, 0, 1.6, y1, p(0, 0, l1)); node(1.6, y1, l1)
        for k2, l2 in enumerate("GN"):
            y2 = y1 + (1.2 if l2 == "G" else -1.2)
            g1, n1 = (l1 == "G"), (l1 == "N")
            edge(1.6, y1, 3.4, y2, p(g1, n1, l2)); node(3.4, y2, l2)
            for l3 in "GN":
                y3 = y2 + (0.55 if l3 == "G" else -0.55)
                g2, n2 = g1 + (l2 == "G"), n1 + (l2 == "N")
                edge(3.4, y2, 5.2, y3, p(g2, n2, l3)); node(5.2, y3, l3)
                path = l1 + l2 + l3
                ax.text(5.55, y3, path, va="center", fontsize=10, family="DejaVu Sans Mono")
    ax.set_xlim(-0.3, 6.4); ax.set_ylim(-4.4, 4.4)
    save(fig, name)

tree("baum_ohne", True)
tree("baum_mit", False)

# ---------- Binomialverteilung ----------
def histo(name, lo, hi, title):
    k = np.arange(0, 26)
    pk = np.array([comb(50, i) * 0.2**i * 0.8**(50 - i) for i in k])
    fig, ax = plt.subplots(figsize=(7.2, 3.4))
    col = [CF1 if lo <= i <= hi else "#c9d6e6" for i in k]
    ax.bar(k, pk, color=col, width=0.8)
    ax.set_xticks(range(0, 26, 2)); ax.set_xlabel("k"); ax.set_ylabel("P(X = k)")
    ax.set_title(title, fontsize=12)
    save(fig, name)

histo("binom_alle", 99, -1, "B(50; 0,2; k)  –  Erwartungswert μ = n·p = 10")
histo("binom_hoechstens8", 0, 8, "P(X ≤ 8) = F(50; 0,2; 8) = 0,30733")
histo("binom_mind12", 12, 50, "P(X ≥ 12) = 1 − F(50; 0,2; 11) = 0,28933")
histo("binom_6bis14", 6, 14, "P(6 ≤ X ≤ 14) = F(14) − F(5) = 0,89125")

print("Grafiken erzeugt:", sorted(os.listdir(OUT)))

# ---------- Grundlagen: Steigung & Kruemmung ----------
fig, axs = plt.subplots(1, 3, figsize=(11, 3.4))
xx = np.linspace(-0.2, 3.2, 300)
q = lambda x: 0.5 * (x - 1.5) ** 2 + 0.3
a = axs[0]; a.plot(xx, q(xx), color=CF, lw=2.6)
for x0 in (0.5, 2.5):
    m = (x0 - 1.5); xt = np.linspace(x0 - 0.7, x0 + 0.7, 5)
    a.plot(xt, q(x0) + m * (xt - x0), color=CF1, lw=1.6); a.plot([x0], [q(x0)], "o", color=CF1)
a.text(0.1, 1.5, "Tangente: Steigung = f′(x₀)", fontsize=10, color=CF1)
a.set_title("Steigung = Tangentensteigung", fontsize=11)
a = axs[1]; a.plot(xx, q(xx), color=CF, lw=2.6)
a.set_title("linksgekrümmt (f″>0): Linkskurve ↺", fontsize=11)
a.annotate("", (2.6, 1.0), (0.4, 1.0), arrowprops=dict(arrowstyle="->", color=CF2, connectionstyle="arc3,rad=0.4", lw=1.8))
a = axs[2]; a.plot(xx, -q(xx) + 2, color=CF, lw=2.6)
a.set_title("rechtsgekrümmt (f″<0): Rechtskurve ↻", fontsize=11)
a.annotate("", (2.6, 1.0), (0.4, 1.0), arrowprops=dict(arrowstyle="->", color=CF2, connectionstyle="arc3,rad=-0.4", lw=1.8))
for a in axs:
    a.set_xticks([]); a.set_yticks([]); a.set_ylim(-0.2, 2.2)
save(fig, "g_kruemmung")

# ---------- Extrempunkt-Arten ----------
fig, axs = plt.subplots(1, 3, figsize=(11, 3.2))
xx = np.linspace(-1.6, 1.6, 300)
for a, fn, t in zip(axs, [lambda x: -x**2, lambda x: x**2, lambda x: x**3],
                   ["Hochpunkt: f′ wechselt + → −", "Tiefpunkt: f′ wechselt − → +", "Terrassenpunkt: f′ = 0, kein VZW"]):
    a.plot(xx, fn(xx), color=CF, lw=2.6); a.plot([0], [0], "ko")
    a.plot([-0.6, 0.6], [0, 0], color=CF1, lw=2)
    a.set_title(t, fontsize=11); a.set_xticks([]); a.set_yticks([]); a.set_ylim(-2.2, 2.2)
save(fig, "g_extremarten")

# ---------- Uebung 2: x^3 - 3x auf [-2;3[ ----------
fu = lambda x: x**3 - 3 * x
xx = np.linspace(-2, 3, 400)
fig, ax = plt.subplots(figsize=(5.2, 4.2))
axes(ax, (-2.5, 3.4), (-3, 19), 1, 2)
ax.plot(xx, fu(xx), color=CF, lw=2.6)
ax.plot([-2], [-2], "o", color=CF); ax.plot([3], [18], "o", mfc="white", mec=CF, mew=2)
ax.plot([-1, 1], [2, -2], "ko", ms=4)
ax.text(-2.45, -0.6, "Rand-TP", fontsize=9); ax.text(-1.4, 3.0, "HP(−1|2)", fontsize=9)
ax.text(1.1, -2.8, "TP(1|−2)", fontsize=9); ax.text(2.0, 17.0, "(3|18) offen", fontsize=9)
save(fig, "ue2_graph")
print("extra ok")

# ---------- Erklaerteil Optimierung: Rechteck mit Umfang 20 ----------
fig, ax = plt.subplots(figsize=(5.2, 4.2))
axes(ax, (-0.8, 11), (-3, 28), 1, 5)
aa = np.linspace(0, 10, 300)
ax.plot(aa, 10 * aa - aa**2, color=CF, lw=2.6)
ax.plot([5], [25], "ko"); ax.text(5.3, 25.6, "Maximum (5|25)", fontsize=10)
ax.plot([0, 10], [0, 0], "o", mfc="white", mec=CF, mew=2)
ax.text(0.25, 1.5, "Rand: A→0", fontsize=9); ax.text(8.2, 1.5, "Rand: A→0", fontsize=9)
ax.set_yticks(range(0, 30, 5)); ax.set_xticks(range(0, 11, 1))
ax.set_xlabel("a in m"); ax.set_ylabel("A(a) in m²")
ax.set_title("A(a) = 10a − a²", fontsize=11)
save(fig, "e_rechteck")

# ---------- Erklaerteil Baumdiagramm: Muenze zweimal ----------
fig, ax = plt.subplots(figsize=(6, 4))
ax.axis("off"); ax.set_xlim(-0.2, 3.4); ax.set_ylim(-0.3, 4.3)
def _n(x, y, t, c=CF):
    ax.text(x, y, t, ha="center", va="center", fontsize=13, color="white",
            bbox=dict(boxstyle="circle,pad=0.3", fc=c, ec="none"))
def _e(x0, y0, x1, y1, t):
    ax.plot([x0, x1], [y0, y1], color="#555", lw=1.4)
    ax.text((x0 + x1) / 2, (y0 + y1) / 2 + 0.18, t, ha="center", fontsize=11)
_n(0, 2, "●", "#888")
for y1, l1 in ((3, "K"), (1, "Z")):
    _e(0.15, 2, 0.95, y1, "½"); _n(1.1, y1, l1)
    for y2, l2 in ((y1 + 0.5, "K"), (y1 - 0.5, "Z")):
        _e(1.25, y1, 2.05, y2, "½"); _n(2.2, y2, l2, CF1 if l2 != l1 else CF2)
        ax.text(2.5, y2, f"{l1}{l2}:  ½·½ = ¼", va="center", fontsize=11)
save(fig, "e_muenze")
print("erklaer ok")

# ---------- Hochformat-Varianten fuer die Videos ----------
fig, axs = plt.subplots(3, 1, figsize=(4.6, 8.4))
xx = np.linspace(-0.2, 3.2, 300)
a = axs[0]; a.plot(xx, q(xx), color=CF, lw=2.6)
for x0 in (0.5, 2.5):
    m = (x0 - 1.5); xt = np.linspace(x0 - 0.7, x0 + 0.7, 5)
    a.plot(xt, q(x0) + m * (xt - x0), color=CF1, lw=1.6); a.plot([x0], [q(x0)], "o", color=CF1)
a.set_title("Steigung = Steigung der Tangente", fontsize=12)
a = axs[1]; a.plot(xx, q(xx), color=CF, lw=2.6)
a.set_title("linksgekrümmt: f″ > 0 (Linkskurve)", fontsize=12)
a.annotate("", (2.6, 1.0), (0.4, 1.0), arrowprops=dict(arrowstyle="->", color=CF2, connectionstyle="arc3,rad=0.4", lw=1.8))
a = axs[2]; a.plot(xx, -q(xx) + 2, color=CF, lw=2.6)
a.set_title("rechtsgekrümmt: f″ < 0 (Rechtskurve)", fontsize=12)
a.annotate("", (2.6, 1.0), (0.4, 1.0), arrowprops=dict(arrowstyle="->", color=CF2, connectionstyle="arc3,rad=-0.4", lw=1.8))
for a in axs:
    a.set_xticks([]); a.set_yticks([]); a.set_ylim(-0.2, 2.2)
fig.tight_layout(); save(fig, "g_kruemmung_v")

fig, axs = plt.subplots(3, 1, figsize=(4.6, 8.4))
xx = np.linspace(-1.6, 1.6, 300)
for a, fn, t in zip(axs, [lambda x: -x**2, lambda x: x**2, lambda x: x**3],
                   ["Hochpunkt: f′ wechselt + → −", "Tiefpunkt: f′ wechselt − → +", "Terrassenpunkt: f′ = 0, kein VZW"]):
    a.plot(xx, fn(xx), color=CF, lw=2.6); a.plot([0], [0], "ko")
    a.plot([-0.6, 0.6], [0, 0], color=CF1, lw=2)
    a.set_title(t, fontsize=12); a.set_xticks([]); a.set_yticks([]); a.set_ylim(-2.2, 2.2)
fig.tight_layout(); save(fig, "g_extremarten_v")

# ---------- Aufgabe 1: Monotonie und Kruemmung mit gestricheltem G_f ----------
from matplotlib.lines import Line2D
xa = np.linspace(-1.2, 5.2, 700)
def _a1_base(ax):
    axes(ax, (-1.2, 5.2), (-2.6, 4.6))
    ax.plot(xa, f1p(xa), color=CF1, lw=2.8, zorder=3)
    ax.plot(xa, f1(xa), color=CF, lw=2.2, ls="--", zorder=3)
    ax.legend(handles=[Line2D([], [], color=CF1, lw=2.8, label="$G_{f'}$ (gegeben)"),
                       Line2D([], [], color=CF, lw=2.2, ls="--", label="$G_f$ (gesucht)")],
              loc="upper center", bbox_to_anchor=(0.5, -0.07), ncol=2, frameon=False, fontsize=11)

fig, ax = plt.subplots(figsize=(7.4, 5.0))
_a1_base(ax)
ax.axvspan(-1.2, 0, color="#e05a47", alpha=.10, lw=0)
ax.axvspan(0, 5.2, color=CF2, alpha=.10, lw=0)
ax.fill_between(xa, f1p(xa), 0, where=f1p(xa) < 0, color="#e05a47", alpha=.30, lw=0)
ax.fill_between(xa, f1p(xa), 0, where=f1p(xa) > 0, color=CF2, alpha=.25, lw=0)
for xv in (0, 3):
    ax.axvline(xv, color=GREY, ls=":", lw=1.3)
ax.text(-0.6, 1.4, "$f'<0$\n$G_f$ fällt ↘", ha="center", fontsize=10.5, color="#b03a2e", fontweight="bold")
ax.text(1.75, 2.75, "$f'>0$  ⇒  $G_f$ steigt ↗", ha="center", fontsize=10.5, color="#1e6b40", fontweight="bold")
ax.text(4.35, 1.05, "$f'>0$\nsteigt ↗", ha="center", fontsize=10, color="#1e6b40", fontweight="bold")
ax.plot([0], [f1(0)], "o", color=CF, ms=7, zorder=4); ax.text(0.12, -2.45, "TP: VZW − → +", color=CF, fontsize=9.5)
ax.plot([3], [f1(3)], "D", color=CF, ms=6, zorder=4); ax.text(3.08, 1.75, "TEP: $f'(3)=0$,\nkein VZW", color=CF, fontsize=9)
ax.plot([0, 3], [0, 0], "o", color=CF1, ms=6, zorder=4)
ax.set_title("Monotonie: Liegt $G_{f'}$ über oder unter der x‑Achse?", fontsize=12)
save(fig, "a1_monotonie")

fig, ax = plt.subplots(figsize=(7.4, 5.0))
_a1_base(ax)
ax.axvspan(-1.2, 1, color=CF2, alpha=.10, lw=0)
ax.axvspan(1, 3, color="#e05a47", alpha=.10, lw=0)
ax.axvspan(3, 5.2, color=CF2, alpha=.10, lw=0)
for xv in (1, 3):
    ax.axvline(xv, color=GREY, ls=":", lw=1.3)
ax.plot([1], [2], "s", color=CF1, ms=7, zorder=4); ax.text(1.08, 2.15, "HP von $G_{f'}$", color=CF1, fontsize=9.5)
ax.plot([3], [0], "s", color=CF1, ms=7, zorder=4); ax.text(3.08, -0.45, "TP von $G_{f'}$", color=CF1, fontsize=9.5)
ax.annotate("", (0.75, 1.75), (0.1, 0.35), arrowprops=dict(arrowstyle="->", color="#1e6b40", lw=2))
ax.annotate("", (2.7, 0.2), (1.4, 1.8), arrowprops=dict(arrowstyle="->", color="#b03a2e", lw=2))
ax.annotate("", (4.15, 2.9), (3.4, 0.25), arrowprops=dict(arrowstyle="->", color="#1e6b40", lw=2))
ax.text(-0.15, 3.45, "$G_{f'}$ steigt\n⇒ $G_f$ links‑\ngekrümmt", ha="center", fontsize=9.5, color="#1e6b40", fontweight="bold")
ax.text(2.0, 3.45, "$G_{f'}$ fällt\n⇒ $G_f$ rechts‑\ngekrümmt", ha="center", fontsize=9.5, color="#b03a2e", fontweight="bold")
ax.text(4.55, -1.6, "$G_{f'}$ steigt\n⇒ links‑\ngekrümmt", ha="center", fontsize=9.5, color="#1e6b40", fontweight="bold")
ax.plot([1], [f1(1)], "o", color=CF, ms=6, zorder=4); ax.text(1.08, f1(1) - 0.45, "WP", color=CF, fontsize=9.5)
ax.plot([3], [f1(3)], "o", color=CF, ms=6, zorder=4); ax.text(2.92, f1(3) + 0.3, "WP (= TEP)", color=CF, fontsize=9.5, ha="right")
ax.set_title("Krümmung: Steigt oder fällt $G_{f'}$?", fontsize=12)
save(fig, "a1_kruemmung")
print("a1 mono/kruemm ok")
