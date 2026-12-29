"""
gen_mse101_galerie.py — Galerie illustrée MSE-101 (MOC, chapitres et modules 7 à 11)
"""
import math
import os
import random
from plot_kit import draw_arrow, draw_dot, draw_panel_frame, draw_text, new_canvas, set_color

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CB, CA, CG, CV, CR, GR = (0.80, 0.88, 1.0), (1.0, 0.90, 0.74), (0.80, 0.94, 0.86), (0.90, 0.85, 1.0), (1.0, 0.85, 0.85), (0.87, 0.89, 0.92)


def fig(nom, titre, panneaux, h=560):
    lignes = (len(panneaux) + 1) // 2
    surf, ctx = new_canvas(1480, 86 + lignes * (h + 16), title=titre)
    for i, (t0, f) in enumerate(panneaux):
        x, y = 24 + 728 * (i % 2), 74 + (h + 16) * (i // 2)
        draw_panel_frame(ctx, x, y, 704, h, title=t0)
        ctx.save()
        ctx.translate(x, y)
        f(ctx)
        ctx.restore()
    surf.write_to_png(os.path.join(OUT, f"mse101_gal_{nom}.png"))


def t(c, x, y, s, size=15, col="text", al="center", **k):
    draw_text(c, x, y, s, size=size, color=col, align=al, valign="center", **k)


def line(c, pts, col="axis", lw=3, dash=None):
    c.save()
    c.new_path()
    for p in pts:
        c.line_to(*p)
    set_color(c, col)
    c.set_line_width(lw)
    if dash:
        c.set_dash(dash)
    c.stroke()
    c.restore()


def poly(c, pts, col, bord=None, lw=2):
    c.new_path()
    for p in pts:
        c.line_to(*p)
    c.close_path()
    set_color(c, col)
    c.fill()
    if bord:
        line(c, list(pts) + [pts[0]], bord, lw)


def rect(c, x, y, w, h, col, bord=None, lw=2):
    poly(c, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], col, bord, lw)


def rond(c, x, y, r, col, bord="axis", s=None, size=15, lw=1.8):
    c.new_path()
    c.arc(x, y, r, 0, 2 * math.pi)
    set_color(c, col)
    c.fill_preserve()
    set_color(c, bord)
    c.set_line_width(lw)
    c.stroke()
    if s:
        t(c, x, y, s, size)


def axes(c, x, y, w, h, xl, yl, dy=26):
    draw_arrow(c, x, y + h, x + w + 14, y + h)
    draw_arrow(c, x, y + h, x, y - 14)
    t(c, x + w / 2, y + h + 24, xl, 14)
    t(c, x - dy, y + h / 2, yl, 14, angle=-math.pi / 2)
    return lambda u, v: (x + u * w, y + h - v * h)


# ---------------------------------------------------------------- bandeau
def b_liaison(c):
    P = axes(c, 90, 80, 500, 150, "distance <i>r</i>", "énergie")
    f = lambda r: (1 / r) ** 12 - 2 * (1 / r) ** 6
    line(c, [P((r - 0.85) / 1.5, 0.62 + 0.55 * f(r)) for r in [0.915 + i * 0.01 for i in range(140)]], "blue", 4)
    line(c, [P(0, 0.62), P(1, 0.62)], "muted", 1.3, [6, 5])
    for i, a in enumerate((400, 452)):
        rond(c, a, 185, 25, CB, "blue")


def reseau(c, x0, y0, nx, ny, d, r, col=CB, bord="blue"):
    for i in range(nx):
        for j in range(ny):
            rond(c, x0 + i * d, y0 + j * d, r, col, bord)


def b_structure(c):
    reseau(c, 80, 85, 7, 4, 46, 21)
    random.seed(4)
    for x, y in [(455, 90), (505, 82), (560, 98), (612, 85), (470, 142), (528, 136), (586, 150), (632, 135), (450, 196), (500, 190), (552, 202), (610, 200), (480, 238), (535, 246), (592, 244)]:
        rond(c, x, y, 21, CA, "amber")
    t(c, 218, 272, "ordonné : cristal")
    t(c, 540, 282, "désordonné : amorphe")


def b_prop(c):
    P = axes(c, 90, 70, 500, 170, "déformation ε", "contrainte σ")
    line(c, [P(0, 0), P(0.06, 0.95)], "red", 4)
    line(c, [P(0, 0), P(0.12, 0.55)] + [P(0.12 + 0.5 * u, 0.55 + 0.22 * math.sin(u * 2.2)) for u in [i / 30 for i in range(31)]], "blue", 4)
    line(c, [P(0, 0), P(0.12, 0.18), P(0.75, 0.2), P(0.97, 0.36)], "green", 4)
    t(c, *P(0.18, 0.96), "céramique", 14, "red")
    t(c, *P(0.70, 0.72), "métal", 14, "blue")
    t(c, *P(0.80, 0.12), "polymère", 14, "green")


def b_piece(c):
    poly(c, [(110, 215), (230, 105), (470, 105), (590, 215)], CA, "amber", 5)
    for a, b in (((230, 105), (290, 215)), ((290, 215), (350, 105)), ((350, 105), (410, 215)), ((410, 215), (470, 105))):
        line(c, [a, b], "amber", 5)
    poly(c, [(110, 217), (92, 250), (128, 250)], GR, "axis")
    poly(c, [(590, 217), (572, 250), (608, 250)], GR, "axis")
    draw_arrow(c, 350, 48, 350, 98, "red", 4)
    t(c, 375, 66, "<i>F</i>", 17, "red")
    t(c, 350, 278, "fonction, contraintes, masse, coût, environnement")


# ---------------------------------------------------------------- atome
def niveaux(c):
    Y = lambda e: 480 + e * 0 - (e + 13.6) / 13.6 * 390
    for n in range(1, 6):
        e = -13.6 / n**2
        line(c, [(150, Y(e)), (560, Y(e))], "blue", 3)
        if n < 5:
            t(c, 140, Y(e), f"<i>n</i> = {n}", 15, al="right")
            t(c, 572, Y(e), f"{e:.2f} eV".replace(".", ",").replace("-", "−"), 14, "muted", al="left")
    line(c, [(150, Y(0)), (560, Y(0))], "red", 2, [7, 5])
    t(c, 355, Y(0) - 16, "0 eV : électron arraché (ionisation)", 14, "red")
    draw_arrow(c, 230, Y(-13.6), 230, Y(-3.4) + 4, "green", 3)
    t(c, 242, 330, "absorption", 14, "green", al="left")
    draw_arrow(c, 430, Y(-3.4), 430, Y(-13.6) - 4, "amber", 3)
    t(c, 442, 330, "émission", 14, "amber", al="left")
    t(c, 352, 525, "<i>E</i><sub>n</sub> = −13,6 / <i>n</i>² eV      photon : <i>h</i>ν = écart entre deux niveaux", 15)


def klech(c):
    noms = "spdf"
    X, Y = lambda l: 170 + 120 * l, lambda n: 95 + 55 * (n - 1)
    cols = [CB, CA, CG, CV]
    for s in range(1, 8):
        cases = [(n, s - n) for n in range(1, 8) if 0 <= s - n < min(n, 4)]
        if len(cases) > 1:
            line(c, [(X(l), Y(n)) for n, l in cases], "red", 2.5)
        n, l = cases[-1]
        draw_arrow(c, X(l), Y(n), X(l) - 62, Y(n) + 28, "red", 2.5)
    for n in range(1, 8):
        for l in range(min(n, 4)):
            if n + l < 8:
                rond(c, X(l), Y(n), 21, cols[l], s=f"{n}{noms[l]}", size=14)
    for l, k in enumerate((2, 6, 10, 14)):
        t(c, X(l), 62, f"{noms[l]} : {k} e⁻", 14, "muted")
    t(c, 352, 498, "1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p 6s …", 16)
    t(c, 352, 530, "Suivre chaque flèche rouge, de haut en bas.", 14, "red")


# ---------------------------------------------------------------- liaisons
def ionique(c):
    for i in range(6):
        for j in range(3):
            p = (i + j) % 2 == 0
            rond(c, 187 + i * 66, 90 + j * 60, 20 if p else 31, CA if p else CG, s="+" if p else "−", size=18)
    t(c, 352, 270, "un électron est transféré : les ions + et − s'attirent", 14)


def covalente(c):
    for x in (290, 414):
        c.save()
        set_color(c, "blue", 0.18)
        c.arc(x, 148, 88, 0, 7)
        c.fill()
        c.restore()
        rond(c, x, 148, 24, CB, "blue", "+", 18)
    rond(c, 352, 132, 8, "red", "red")
    rond(c, 352, 164, 8, "red", "red")
    t(c, 352, 270, "deux électrons partagés, dans une direction précise", 14)


def metallique(c):
    for i in range(7):
        for j in range(3):
            rond(c, 154 + i * 66, 85 + j * 64, 19, CB, "blue", "+", 17)
    random.seed(2)
    for i in range(6):
        for j in range(2):
            rond(c, 187 + i * 66 + random.randint(-7, 7), 117 + j * 64 + random.randint(-6, 6), 6, "red", "red")
    t(c, 352, 270, "ions + dans un bain d'électrons libres : ça conduit", 14)


def pont_h(c):
    def eau(x, y, a):
        for s in (-1, 1):
            hx, hy = x + 50 * math.cos(a + s * 0.91), y + 50 * math.sin(a + s * 0.91)
            line(c, [(x, y), (hx, hy)], "axis", 5)
            rond(c, hx, hy, 15, (1, 1, 1), s="H", size=13)
        rond(c, x, y, 26, CR, "red", "O", 16)
    eau(200, 150, 0.91)
    line(c, [(266, 150), (394, 150)], "purple", 4, [7, 7])
    eau(420, 150, 0.0)
    t(c, 330, 125, "pont H", 14, "purple")
    t(c, 352, 270, "H entre deux atomes parmi F, O, N : faible, mais décisif", 14)


# ---------------------------------------------------------------- polymères
def onde(x0, x1, y, a, k, ph=0):
    return [(x, y + a * math.sin(k * (x - x0) + ph)) for x in range(x0, x1 + 1, 4)]


def poly_tp(c):
    for i, col in enumerate(("blue", "cyan", "purple", "green")):
        line(c, onde(90, 614, 85 + 45 * i, 20, 0.03 + 0.006 * i, i), col, 4)
    t(c, 352, 262, "chaînes séparées : chauffées, elles glissent", 14)
    t(c, 352, 284, "se refond, donc recyclable (PE, PET, PMMA)", 14, "green")


def poly_el(c):
    ch = [onde(90, 614, 85 + 45 * i, 20, 0.03, i * 2) for i in range(4)]
    for p in ch:
        line(c, p, "blue", 4)
    for i, k in ((0, 40), (1, 90), (2, 25), (2, 110)):
        line(c, [ch[i][k], ch[i + 1][k]], "red", 4)
        rond(c, *ch[i][k], 6, "red", "red")
        rond(c, *ch[i + 1][k], 6, "red", "red")
    t(c, 352, 262, "quelques ponts : s'étire beaucoup, puis revient", 14)
    t(c, 352, 284, "ne se refond pas (caoutchouc, silicone)", 14, "red")


def poly_td(c):
    ch = [onde(90, 614, 85 + 45 * i, 12, 0.04, i * 2) for i in range(4)]
    for p in ch:
        line(c, p, "blue", 4)
    for i in range(3):
        for k in range(8 + 5 * i, 130, 15):
            line(c, [ch[i][k], ch[i + 1][k]], "red", 4)
    t(c, 352, 262, "réseau très serré : rigide et cassant", 14)
    t(c, 352, 284, "ne se refond pas (époxy, bakélite)", 14, "red")


def poly_sc(c):
    for x in (170, 460):
        rect(c, x - 14, 72, 128, 160, CG)
        for i in range(7):
            line(c, [(x + i * 16, 80), (x + i * 16, 224)], "green", 4)
            if i < 6:
                yy = 80 if i % 2 else 224
                c.new_path()
                s = -1 if i % 2 else 1
                (c.arc if s > 0 else c.arc_negative)(x + 8 + i * 16, yy, 8, 0, math.pi)
                set_color(c, "green")
                c.set_line_width(4)
                c.stroke()
    for i in range(4):
        line(c, onde(285, 445, 90 + 40 * i, 15, 0.07, i * 1.7), "blue", 4)
    t(c, 220, 262, "cristallin : plié, dense", 14, "green")
    t(c, 500, 262, "entre les deux : amorphe", 14, "blue")
    t(c, 352, 284, "<i>T</i><sub>g</sub> : la partie amorphe ramollit.  <i>T</i><sub>f</sub> : les cristaux fondent.", 14)


# ---------------------------------------------------------------- durcissement
def grille(c, sub=()):
    for i in range(9):
        for j in range(4):
            if (i, j) in sub:
                rond(c, 128 + i * 56, 80 + j * 48, 25, CA, "amber")
            else:
                rond(c, 128 + i * 56, 80 + j * 48, 19, CB, "blue")


def solsol(c):
    grille(c, {(2, 1), (5, 2), (7, 0)})
    t(c, 352, 272, "des atomes étrangers déforment le réseau", 14)


def disl(c, x, y, s=1.0, col="red"):
    line(c, [(x - 15 * s, y), (x + 15 * s, y)], col, 4)
    line(c, [(x, y), (x, y - 22 * s)], col, 4)


def precip(c):
    for x, y in ((190, 100), (190, 200), (352, 95), (352, 205), (514, 100), (514, 200)):
        rond(c, x, y, 20, CV, "purple")
    pts = [(300, 62), (330, 80), (322, 100), (340, 120)]
    c.new_path()
    c.move_to(330, 60)
    c.line_to(330, 92)
    c.curve_to(330, 120, 440, 130, 440, 150)
    c.curve_to(440, 170, 330, 180, 330, 208)
    c.line_to(330, 240)
    set_color(c, "red")
    c.set_line_width(4)
    c.stroke()
    draw_arrow(c, 448, 150, 488, 150, "red", 3)
    t(c, 262, 150, "dislocation", 14, "red")
    t(c, 352, 272, "la dislocation reste accrochée aux petits grains durs", 14)


def ecrou(c):
    random.seed(7)
    for i in range(26):
        disl(c, 110 + (i % 9) * 60 + random.randint(-14, 14), 100 + (i // 9) * 62 + random.randint(-10, 10), 0.8)
    t(c, 352, 272, "déformer crée des dislocations, qui se gênent entre elles", 14)


def grains(c):
    P = [[(100, 60), (250, 60), (220, 150), (100, 170)], [(250, 60), (430, 60), (400, 140), (220, 150)], [(430, 60), (604, 60), (604, 160), (400, 140)], [(100, 170), (220, 150), (270, 245), (100, 245)], [(220, 150), (400, 140), (450, 245), (270, 245)], [(400, 140), (604, 160), (604, 245), (450, 245)]]
    for i, p in enumerate(P):
        poly(c, p, [CB, CG, CA, CV, CR, CB][i])
        x, y = sum(q[0] for q in p) / 4, sum(q[1] for q in p) / 4
        a = i * 0.7
        for k in (-20, 0, 20):
            dx, dy = 38 * math.cos(a), 38 * math.sin(a)
            nx, ny = -k * math.sin(a), k * math.cos(a)
            line(c, [(x - dx + nx, y - dy + ny), (x + dx + nx, y + dy + ny)], "muted", 1.5)
    for p in P:
        line(c, p + [p[0]], "axis", 4)
    t(c, 352, 272, "chaque joint arrête la dislocation : grains fins = plus dur", 14)


# ---------------------------------------------------------------- pile
def cellule(c, x, col, metal, ion, cm):
    rect(c, x, 250, 210, 190, col)
    line(c, [(x, 205), (x, 440), (x + 210, 440), (x + 210, 205)], "axis", 4)
    rect(c, x + 80, 165, 50, 215, cm, "axis")
    t(c, x + 105, 210, f"<b>{metal}</b>", 16)
    t(c, x + 165, 415, ion, 15)


def pile(c):
    cellule(c, 70, CV, "Zn", "Zn²⁺", GR)
    cellule(c, 424, CB, "Cu", "Cu²⁺", (0.93, 0.66, 0.45))
    line(c, [(175, 165), (175, 95), (320, 95)], "axis", 3)
    line(c, [(384, 95), (529, 95), (529, 165)], "axis", 3)
    rond(c, 352, 95, 32, (1, 1, 1), s="1,10 V", size=13)
    draw_arrow(c, 205, 78, 300, 78, "red", 3)
    draw_arrow(c, 404, 78, 499, 78, "red", 3)
    t(c, 252, 60, "e⁻", 16, "red")
    t(c, 452, 60, "e⁻", 16, "red")
    c.new_path()
    c.move_to(250, 330)
    c.line_to(250, 235)
    c.curve_to(250, 195, 454, 195, 454, 235)
    c.line_to(454, 330)
    set_color(c, CA)
    c.set_line_width(26)
    c.stroke()
    t(c, 352, 205, "pont salin", 14)
    t(c, 175, 468, "<b>ANODE (−)</b> : oxydation", 15, "purple")
    t(c, 175, 494, "Zn → Zn²⁺ + 2 e⁻", 15)
    t(c, 529, 468, "<b>CATHODE (+)</b> : réduction", 15, "blue")
    t(c, 529, 494, "Cu²⁺ + 2 e⁻ → Cu", 15)
    t(c, 352, 530, "réaction spontanée : Δ<i>G</i> &lt; 0, Δ<i>E</i> &gt; 0", 15, "green")


def electrolyse(c):
    rect(c, 130, 250, 444, 190, CG)
    line(c, [(130, 205), (130, 440), (574, 440), (574, 205)], "axis", 4)
    rect(c, 200, 165, 50, 215, GR, "axis")
    rect(c, 454, 165, 50, 215, GR, "axis")
    rect(c, 448, 262, 62, 122, (0.70, 0.78, 0.86), "slate")
    line(c, [(225, 165), (225, 95), (300, 95)], "axis", 3)
    line(c, [(404, 95), (479, 95), (479, 165)], "axis", 3)
    rect(c, 300, 70, 104, 50, (1, 1, 1), "axis")
    t(c, 352, 95, "+  source  −", 11)
    draw_arrow(c, 235, 140, 235, 105, "red", 3)
    draw_arrow(c, 490, 105, 490, 150, "red", 3)
    t(c, 262, 135, "e⁻", 16, "red")
    t(c, 515, 128, "e⁻", 16, "red")
    for y in (290, 340):
        rond(c, 340, y, 21, CB, "blue", "M²⁺", 12)
        draw_arrow(c, 368, y, 438, y, "blue", 3)
    t(c, 225, 468, "<b>ANODE (+)</b> : oxydation", 15, "purple")
    t(c, 479, 468, "<b>CATHODE (−)</b> : dépôt", 15, "blue")
    t(c, 352, 498, "métal déposé : <i>n</i> = <i>It</i> / (<i>zF</i>)", 16)
    t(c, 352, 530, "réaction forcée par la source : les signes + et − s'inversent", 15, "red")


# ---------------------------------------------------------------- corrosion
def goutte(c):
    rect(c, 60, 300, 584, 150, GR, "axis")
    c.new_path()
    c.move_to(140, 300)
    c.curve_to(190, 120, 514, 120, 564, 300)
    c.close_path()
    set_color(c, CB)
    c.fill_preserve()
    set_color(c, "blue")
    c.set_line_width(3)
    c.stroke()
    poly(c, [(300, 300), (404, 300), (385, 330), (352, 342), (319, 330)], (1, 1, 1), "purple", 3)
    t(c, 352, 215, "peu de O₂", 15, "purple")
    t(c, 352, 262, "Fe → Fe²⁺ + 2 e⁻", 15)
    for s in (-1, 1):
        draw_arrow(c, 352 + s * 270, 175, 352 + s * 190, 235, "green", 3)
        t(c, 352 + s * 282, 155, "O₂", 17, "green")
        draw_arrow(c, 352 + s * 62, 365, 352 + s * 170, 330, "red", 3)
        t(c, 352 + s * 140, 372, "e⁻", 16, "red")
        t(c, 352 + s * 240, 280, "rouille", 14, "amber")
    t(c, 352, 415, "<b>fer</b>", 17)
    t(c, 352, 480, "centre = anode (le fer se dissout), bord = cathode (O₂ réduit)", 15)
    t(c, 352, 515, "O₂ + 2 H₂O + 4 e⁻ → 4 OH⁻", 15, "green")


def galva(c):
    for x, cm, nom, ton in ((50, (0.78, 0.80, 0.92), "Zn", "zinc : MOINS noble que le fer"), (380, (0.80, 0.84, 0.80), "Sn", "étain : PLUS noble que le fer")):
        rect(c, x, 250, 274, 130, GR, "axis")
        rect(c, x, 205, 100, 45, cm, "axis")
        rect(c, x + 174, 205, 100, 45, cm, "axis")
        t(c, x + 26, 228, nom, 16)
        t(c, x + 248, 228, nom, 16)
        t(c, x + 137, 345, "acier", 16)
        t(c, x + 137, 90, ton, 14)
        t(c, x + 137, 180, "rayure", 13, "muted")
    draw_arrow(c, 145, 238, 105, 212, "purple", 4)
    draw_arrow(c, 229, 238, 269, 212, "purple", 4)
    t(c, 187, 425, "le <b>zinc</b> se dissout", 15, "green")
    t(c, 187, 452, "l'acier reste protégé", 15, "green")
    poly(c, [(482, 250), (552, 250), (538, 305), (517, 318), (496, 305)], (1, 1, 1), "red", 3)
    t(c, 517, 425, "l'<b>acier</b> se dissout", 15, "red")
    t(c, 517, 452, "et le trou se creuse vite", 15, "red")
    t(c, 352, 515, "Le métal au plus petit <i>E</i><sup>0</sup> est l'anode : c'est lui qui se corrode.", 15)


# ---------------------------------------------------------------- acides-bases
KA, KW = 10**-4.75, 1e-14


def ph_titrage(v):
    n = 50 + v
    na, ca = 0.1 * v / n, 0.1 * 50 / n
    a, b = 0.0, 14.0
    for _ in range(60):
        m = (a + b) / 2
        h = 10**-m
        a, b = (m, b) if na + h - KW / h - ca * KA / (KA + h) > 0 else (a, m)
    return a


def titrage(c):
    P = axes(c, 90, 70, 560, 390, "volume de base forte ajouté [mL]", "pH", 52)
    X = lambda v, p: P(v / 90, p / 14)
    a, b = X(8, 0), X(42, 14)
    rect(c, a[0], b[1], b[0] - a[0], a[1] - b[1], CG)
    for p in range(0, 15, 2):
        t(c, 82, X(0, p)[1], str(p), 12, "muted", al="right")
    line(c, [X(0, 4.75), X(25, 4.75), X(25, 0)], "green", 2, [6, 5])
    pe = ph_titrage(50)
    line(c, [X(0, 7), X(90, 7)], "muted", 1.5, [3, 5])
    line(c, [X(v / 4, ph_titrage(v / 4)) for v in range(0, 361)], "blue", 4)
    draw_dot(c, *X(25, 4.75), 7, "green")
    draw_dot(c, *X(50, pe), 7, "red")
    t(c, *X(25, 6.0), "zone tampon", 15, "green")
    t(c, *X(27, 3.7), "moitié : pH = p<i>K</i><sub>a</sub>", 14, "green", al="left")
    t(c, *X(53, pe), f"équivalence : pH ≈ {pe:.1f} (&gt; 7)".replace(".", ","), 14, "red", al="left")
    t(c, 352, 520, "acide acétique 0,1 M (50 mL) + soude 0,1 M", 15)


def especes(c):
    P = axes(c, 90, 70, 560, 390, "pH", "part de chaque forme")
    f = lambda p: 1 / (1 + 10 ** (4.75 - p))
    ps = [i / 20 for i in range(0, 201)]
    line(c, [P(p / 10, 1 - f(p)) for p in ps], "purple", 4)
    line(c, [P(p / 10, f(p)) for p in ps], "cyan", 4)
    line(c, [P(0.475, 0), P(0.475, 1)], "muted", 2, [6, 5])
    draw_dot(c, *P(0.475, 0.5), 8, "red")
    t(c, *P(0.18, 0.9), "HA domine", 17, "purple")
    t(c, *P(0.80, 0.9), "A⁻ domine", 17, "cyan")
    t(c, *P(0.5, 0.5), "50 / 50 à pH = p<i>K</i><sub>a</sub>", 14, "red", al="left")
    for p in range(0, 11, 2):
        t(c, *(lambda q: (q[0], q[1] + 10))(P(p / 10, 0)), str(p), 11, "muted")
    t(c, 352, 520, "p<i>K</i><sub>a</sub> − 1 : 10 fois plus de HA.   p<i>K</i><sub>a</sub> + 1 : 10 fois plus de A⁻.", 15)


# ---------------------------------------------------------------- thermo
def enthalpie(c):
    for x, a, b, col, nom, sg in ((60, 0.72, 0.25, "red", "exothermique", "Δ<i>H</i> &lt; 0 : chaleur dégagée"), (390, 0.25, 0.72, "blue", "endothermique", "Δ<i>H</i> &gt; 0 : chaleur absorbée")):
        Y = lambda v: 270 - 200 * v
        line(c, [(x, Y(a)), (x + 95, Y(a))], "axis", 5)
        line(c, [(x + 170, Y(b)), (x + 265, Y(b))], "axis", 5)
        t(c, x + 47, Y(a) - 16, "réactifs", 13)
        t(c, x + 217, Y(b) + (18 if a > b else -16), "produits", 13)
        draw_arrow(c, x + 132, Y(a), x + 132, Y(b), col, 4)
        t(c, x + 132, 64, f"<b>{nom}</b>", 15, col)
        t(c, x + 132, 262, sg, 14)


def gibbs(c):
    P = axes(c, 90, 62, 390, 185, "température <i>T</i>", "Δ<i>G</i>")
    line(c, [P(0, 0.5), P(1, 0.5)], "axis", 2)
    for h, s, col, txt in ((0.42, 0.30, "red", "Δ<i>H</i>&gt;0, Δ<i>S</i>&lt;0 : jamais"), (0.28, -0.62, "blue", "Δ<i>H</i>&gt;0, Δ<i>S</i>&gt;0 : à haute <i>T</i>"), (-0.28, 0.55, "amber", "Δ<i>H</i>&lt;0, Δ<i>S</i>&lt;0 : à basse <i>T</i>"), (-0.40, -0.08, "green", "Δ<i>H</i>&lt;0, Δ<i>S</i>&gt;0 : toujours")):
        s = 0.06 if col == "red" else s
        line(c, [P(0, 0.5 + h), P(1, 0.5 + h + s)], col, 4)
        t(c, 495, {"red": 66, "amber": 108, "blue": 192, "green": 234}[col], txt, 11.5, col, al="left")
    t(c, 495, 150, "sous 0 : spontané", 11.5, al="left")


def minimum_g(c):
    P = axes(c, 90, 62, 520, 175, "avancement : réactifs → produits", "<i>G</i>")
    a = 0.55
    g = lambda u: -a * u + u * math.log(u) + (1 - u) * math.log(1 - u)
    us = [0.004 + i * 0.992 / 200 for i in range(201)]
    m = 1 / (1 + math.exp(-a))
    F = lambda u: P(u, 0.12 + 0.75 * (g(u) - g(m)) / (0 - g(m)))
    line(c, [F(u) for u in us], "purple", 4)
    draw_dot(c, *F(m), 9, "red")
    draw_arrow(c, F(0.16)[0], F(0.16)[1] - 14, F(0.36)[0], F(0.36)[1] - 14, "green", 3)
    draw_arrow(c, F(0.96)[0] - 8, F(0.96)[1] - 14, F(0.84)[0], F(0.84)[1] - 16, "green", 3)
    t(c, *P(0.27, 0.85), "<i>Q</i> &lt; <i>K</i> : vers les produits", 14, "green")
    t(c, *P(0.80, 0.97), "<i>Q</i> &gt; <i>K</i> : vers les réactifs", 14, "green")
    t(c, F(m)[0], F(m)[1] - 32, "équilibre : <i>Q</i> = <i>K</i>", 14, "red")


def chatelier(c):
    for x, w, n, titre in ((70, 230, 0, "volume grand"), (440, 130, 1, "on comprime")):
        rect(c, x, 80, w, 130, (1, 1, 1), "axis", 4)
        random.seed(3)
        if n == 0:
            for i in range(4):
                rond(c, x + 30 + i * 55, 108 + (i % 2) * 24, 8, "blue", "blue")
                rond(c, x + 48 + i * 50, 170 + (i % 2) * 16, 8, "amber", "amber")
        else:
            for i in range(4):
                a, b = x + 32 + (i % 2) * 60, 115 + (i // 2) * 55
                rond(c, a - 7, b, 8, "blue", "blue")
                rond(c, a + 7, b, 8, "amber", "amber")
        t(c, x + w / 2, 62, titre, 14)
    draw_arrow(c, 325, 145, 415, 145, "red", 4)
    t(c, 185, 232, "8 particules de gaz", 14)
    t(c, 505, 232, "4 particules de gaz", 14)
    t(c, 352, 262, "pression ↑ : vers le côté avec moins de moles de gaz", 14)
    t(c, 352, 284, "température ↑ : dans le sens endothermique", 14)


# ---------------------------------------------------------------- thermique
def interface(c):
    P = axes(c, 90, 70, 560, 380, "position", "température")
    T1, T2, e1, e2 = 0.12, 0.92, 3.0, 1.0
    ts = (e1 * T1 + e2 * T2) / (e1 + e2)
    a, b = P(0, 1), P(0.5, 0)
    rect(c, a[0] + 2, a[1], b[0] - a[0], b[1] - a[1] - 2, CB)
    a, b = P(0.5, 1), P(1, 0)
    rect(c, a[0], a[1], b[0] - a[0], b[1] - a[1] - 2, CA)
    L1, L2 = 0.13, 0.08
    f = lambda u: T1 + (ts - T1) * math.erfc((0.5 - u) / (2 * L1)) if u < 0.5 else T2 + (ts - T2) * math.erfc((u - 0.5) / (2 * L2))
    line(c, [P(i / 300, f(i / 300)) for i in range(301)], "red", 4)
    for u, s, tt in ((0.5 - L1, "<i>L</i><sub>1</sub>", (T1 + ts) / 2), (0.5 + L2, "<i>L</i><sub>2</sub>", (T2 + ts) / 2)):
        line(c, [P(u, 0), P(u, tt)], "axis", 2, [6, 5])
        draw_dot(c, *P(u, f(u)), 6, "axis")
        t(c, P((0.5 + u) / 2, 0)[0], P(0, 0.05)[1], s, 14)
    draw_dot(c, *P(0.5, ts), 8, "red")
    t(c, *P(0.485, ts + 0.05), "<i>T</i>*", 19, "red", al="right")
    t(c, *P(0.14, T1 + 0.06), "<i>T</i><sub>1</sub>", 17)
    t(c, *P(0.90, T2 - 0.06), "<i>T</i><sub>2</sub>", 17)
    t(c, *P(0.22, 0.88), "corps 1 : grande effusivité", 14, "blue")
    t(c, *P(0.79, 0.20), "corps 2 : petite", 14, "amber")
    draw_arrow(c, *P(0.62, 0.42), *P(0.40, 0.42), "purple", 4)
    t(c, *P(0.70, 0.42), "chaleur", 14, "purple")
    t(c, 352, 505, "<i>T</i>* = (<i>e</i><sub>1</sub><i>T</i><sub>1</sub> + <i>e</i><sub>2</sub><i>T</i><sub>2</sub>) / (<i>e</i><sub>1</sub> + <i>e</i><sub>2</sub>)      <i>e</i> = √(<i>k</i>ρ<i>c</i><sub>p</sub>)      <i>L</i> = √(<i>at</i>)", 15)
    t(c, 352, 535, "<i>T</i>* est du côté du corps à la plus grande effusivité.", 14, "red")


def barre(c):
    t(c, 352, 62, "Libre : elle s'allonge, σ = 0", 16, "green")
    rect(c, 60, 90, 24, 100, GR, "axis")
    rect(c, 84, 115, 400, 50, CA, "amber")
    rect(c, 484, 115, 60, 50, CR, "red")
    draw_arrow(c, 484, 190, 544, 190, "red", 3)
    t(c, 514, 212, "Δ<i>L</i> = α<i>L</i>Δ<i>T</i>", 15, "red")
    t(c, 352, 268, "Bloquée et chauffée : elle pousse, compression", 16, "red")
    for x in (60, 620):
        rect(c, x, 295, 24, 100, GR, "axis")
    rect(c, 84, 320, 536, 50, CR, "red")
    draw_arrow(c, 90, 345, 175, 345, "red", 5)
    draw_arrow(c, 614, 345, 529, 345, "red", 5)
    t(c, 352, 345, "σ = −<i>E</i>αΔ<i>T</i>", 18)
    t(c, 352, 445, "ε<sub>totale</sub> = αΔ<i>T</i> + σ/<i>E</i>", 18)
    t(c, 352, 485, "bloquée : ε<sub>totale</sub> = 0.    collée à un autre : ε<sub>totale</sub> = celle de l'autre.", 14)
    t(c, 352, 520, "Bloquée et refroidie : c'est l'inverse, traction.", 14, "blue")


# ---------------------------------------------------------------- diffusion
def sauts(c):
    for x0, titre in ((70, "interstitiel : rapide"), (390, "par lacune : lent")):
        t(c, x0 + 122, 68, f"<b>{titre}</b>", 15)
        for i in range(5):
            for j in range(5):
                if x0 == 390 and (i, j) == (3, 2):
                    c.save()
                    c.set_dash([5, 5])
                    c.new_path()
                    c.arc(x0 + 5 + i * 60, 120 + j * 60, 24, 0, 7)
                    set_color(c, "red")
                    c.set_line_width(2.5)
                    c.stroke()
                    c.restore()
                    continue
                a = x0 == 390 and (i, j) == (2, 2)
                rond(c, x0 + 5 + i * 60, 120 + j * 60, 24, CA if a else CB, "amber" if a else "blue")
    rond(c, 165, 210, 10, "red", "red")
    draw_arrow(c, 177, 210, 214, 210, "red", 3)
    draw_arrow(c, 530, 240, 566, 240, "red", 4)
    t(c, 192, 405, "petit atome (C, H, N)", 14)
    t(c, 192, 430, "entre les gros", 14)
    t(c, 515, 405, "atome de même taille :", 14)
    t(c, 515, 430, "il lui faut une place vide", 14)
    t(c, 352, 500, "<i>D</i> = <i>D</i><sub>0</sub> e<sup>−Q/RT</sup> : plus chaud, beaucoup plus rapide", 16)


def profils(c):
    P = axes(c, 90, 70, 560, 380, "profondeur <i>x</i>", "concentration")
    for L, col, s in ((0.07, "blue", "<i>t</i>"), (0.14, "green", "4<i>t</i>"), (0.28, "red", "16<i>t</i>")):
        line(c, [P(i / 200, 0.9 * math.erfc(i / 200 / (2 * L))) for i in range(201)], col, 4)
        line(c, [P(L, 0), P(L, 0.45)], col, 2, [6, 5])
        draw_dot(c, *P(L, 0.9 * math.erfc(0.5)), 6, col)
        t(c, P(L, 0)[0] + 5, P(0, 0.52)[1], s, 16, col, al="left")
    line(c, [P(0, 0.45), P(0.4, 0.45)], "muted", 1.5, [4, 5])
    t(c, *P(0.42, 0.45), "moitié de la surface", 13, "muted", al="left")
    t(c, *P(0.6, 0.86), "<i>L</i><sub>c</sub> = √(<i>Dt</i>)", 20)
    t(c, *P(0.6, 0.75), "2 fois plus profond = 4 fois plus long", 15)
    t(c, 352, 510, "exemple : cémentation de l'acier, surface maintenue riche en carbone", 14)


# ---------------------------------------------------------------- mécanique
def fissure(c):
    rect(c, 150, 95, 404, 125, CB, "blue")
    poly(c, [(150, 152), (300, 158), (150, 164)], (1, 1, 1), "red", 3)
    for x in (200, 290, 380, 470):
        draw_arrow(c, x, 90, x, 62, "axis", 3)
        draw_arrow(c, x, 225, x, 250, "axis", 3)
    t(c, 510, 75, "σ", 18)
    t(c, 220, 184, "<i>l</i>", 18, "red")
    t(c, 440, 158, "<i>K</i> = σ√(π<i>l</i>)", 17)
    t(c, 352, 275, "rupture si <i>K</i> ≥ <i>K</i><sub>1C</sub> (<i>l</i> en mètres !)", 15, "red")


def cycle(c):
    P = axes(c, 90, 68, 500, 175, "temps", "σ")
    line(c, [P(i / 200, 0.52 + 0.34 * math.sin(i / 200 * 6 * math.pi)) for i in range(201)], "blue", 4)
    for v, s in ((0.86, "σ<sub>max</sub>"), (0.52, "σ<sub>moy</sub>"), (0.18, "σ<sub>min</sub>")):
        line(c, [P(0, v), P(1, v)], "muted", 1.5, [6, 5])
        t(c, *P(1.02, v), s, 15, al="left")
    draw_arrow(c, *P(0.75, 0.52), *P(0.75, 0.86), "red", 3)
    t(c, *P(0.765, 0.66), "σ<sub>a</sub>", 16, "red", al="left")


def goodman(c):
    P = axes(c, 100, 62, 480, 185, "contrainte moyenne σ<sub>moy</sub>", "amplitude σ<sub>a</sub>")
    poly(c, [P(0, 0), P(0, 0.85), P(0.9, 0)], CG)
    line(c, [P(0, 0.85), P(0.9, 0)], "blue", 4)
    t(c, *P(0.03, 0.95), "σ<sub>a</sub><sup>0</sup> (moyenne nulle)", 13, "blue", al="left")
    t(c, *P(0.94, 0.12), "σ<sub>m</sub>", 16, "blue")
    t(c, *P(0.25, 0.28), "ça tient", 16, "green")
    t(c, *P(0.70, 0.62), "ça casse", 16, "red")
    draw_dot(c, *P(0.45, 0.425), 6, "blue")


def miner(c):
    x = 80
    for w, col, b, s in ((160, CB, "blue", "30 %"), (215, CA, "amber", "40 %"), (161, CR, "red", "30 %")):
        rect(c, x, 110, w, 60, col, b, 3)
        t(c, x + w / 2, 140, s, 17)
        x += w
    for a, s in ((160, "σ<sub>a1</sub>"), (347, "σ<sub>a2</sub>"), (535, "σ<sub>a3</sub>")):
        t(c, a, 88, s, 15)
    line(c, [(616, 75), (616, 195)], "red", 5)
    t(c, 616, 62, "rupture", 14, "red")
    t(c, 352, 215, "chaque série de cycles use une part de la vie", 14)
    t(c, 352, 255, "<i>n</i><sub>1</sub>/<i>N</i><sub>1</sub> + <i>n</i><sub>2</sub>/<i>N</i><sub>2</sub> + <i>n</i><sub>3</sub>/<i>N</i><sub>3</sub> = 1", 17)


# ---------------------------------------------------------------- électrique / magnétique
def bandes(c):
    for x, bas, haut, nom, ex in ((60, 300, 300, "métal", "pas de gap"), (270, 300, 250, "semi-conducteur", "Si : 1,1 eV"), (480, 300, 140, "isolant", "diamant : 5,5 eV")):
        rect(c, x, bas, 165, 120, CB, "blue")
        rect(c, x, haut - 70, 165, 70, CA if haut < bas else CB, "amber" if haut < bas else "blue")
        t(c, x + 82, 450, f"<b>{nom}</b>", 16)
        t(c, x + 82, 478, ex, 14, "muted")
        t(c, x + 82, 365, "valence", 14)
        t(c, x + 82, haut - 35, "conduction", 14)
        if haut < bas:
            draw_arrow(c, x + 82, bas - 4, x + 82, haut + 4, "red", 3)
            t(c, x + 94, (bas + haut) / 2, "gap", 14, "red", al="left")
    t(c, 352, 525, "Plus le gap est grand, moins il y a d'électrons libres.", 15)


def hysteresis(c):
    P = lambda u, v: (352 + 260 * u, 275 - 180 * v)
    draw_arrow(c, 70, 275, 640, 275)
    draw_arrow(c, 352, 480, 352, 65)
    t(c, 625, 298, "<i>H</i>", 17)
    t(c, 375, 72, "<i>M</i>", 17)
    us = [-1 + i / 100 for i in range(201)]
    for hc, k, col in ((0.42, 6, "red"), (0.05, 9, "blue")):
        for s in (1, -1):
            line(c, [P(u, 0.93 * math.tanh(k * (u - s * hc))) for u in us], col, 4)
    draw_dot(c, *P(0.42, 0), 7, "red")
    draw_dot(c, *P(0, 0.93 * math.tanh(6 * 0.42)), 7, "red")
    t(c, *P(0.45, -0.1), "champ coercitif", 14, "red", al="left")
    t(c, *P(-0.05, 1.02), "aimantation rémanente", 14, "red", al="right")
    t(c, *P(0.55, -0.55), "large : aimant <b>dur</b>", 15, "red", al="left")
    t(c, *P(0.55, -0.70), "(aimant permanent)", 13, "red", al="left")
    t(c, *P(-1.08, 0.62), "étroit :", 15, "blue", al="left")
    t(c, *P(-1.08, 0.48), "aimant <b>doux</b>", 15, "blue", al="left")
    t(c, *P(-1.08, 0.34), "(transformateur)", 13, "blue", al="left")
    t(c, 352, 525, "ferromagnétique : l'aimantation garde la mémoire du champ", 15)


if __name__ == "__main__":
    fig("vue_ensemble", "Le fil du cours : de l'atome à la pièce", [("1. Les atomes se lient", b_liaison), ("2. Ils s'organisent", b_structure), ("3. Cela fixe les propriétés", b_prop), ("4. On choisit le matériau et on dimensionne", b_piece)], 306)
    fig("atome", "L'atome : niveaux d'énergie et remplissage", [("Niveaux de l'hydrogène", niveaux), ("Ordre de remplissage (Klechkowski)", klech)])
    fig("liaisons", "Les liaisons", [("Ionique", ionique), ("Covalente", covalente), ("Métallique", metallique), ("Pont hydrogène", pont_h)], 306)
    fig("polymeres", "Les polymères", [("Thermoplastique", poly_tp), ("Élastomère", poly_el), ("Thermodurcissable", poly_td), ("Thermoplastique semi-cristallin", poly_sc)], 306)
    fig("durcissements", "Les 4 façons de durcir un métal : bloquer les dislocations", [("1. Solution solide", solsol), ("2. Précipités", precip), ("3. Écrouissage", ecrou), ("4. Joints de grains", grains)], 306)
    fig("pile", "Pile et électrolyse", [("Pile (Daniell) : elle fournit du courant", pile), ("Électrolyse : on fournit le courant", electrolyse)])
    fig("corrosion", "Corrosion et protection", [("Goutte d'eau sur du fer", goutte), ("Revêtement rayé : qui se corrode ?", galva)])
    fig("acide_base", "Acide faible, base conjuguée et tampon", [("Titrage d'un acide faible", titrage), ("Qui domine selon le pH ?", especes)])
    fig("thermo", "Thermodynamique : chaleur, spontanéité, équilibre", [("Enthalpie", enthalpie), ("Δ<i>G</i> = Δ<i>H</i> − <i>T</i>Δ<i>S</i>", gibbs), ("L'équilibre est le minimum de <i>G</i>", minimum_g), ("Le Châtelier", chatelier)], 306)
    fig("thermique", "Thermique : interface et dilatation", [("Deux corps mis en contact", interface), ("Contrainte thermique", barre)])
    fig("diffusion", "Diffusion dans un solide", [("Comment un atome se déplace", sauts), ("Jusqu'où il va", profils)])
    fig("rupture_fatigue", "Rupture et fatigue", [("Fissure", fissure), ("Un cycle de fatigue", cycle), ("Goodman", goodman), ("Miner", miner)], 306)
    fig("elec_magn", "Propriétés électriques et magnétiques", [("Bandes d'énergie", bandes), ("Cycle d'hystérèse", hysteresis)])
