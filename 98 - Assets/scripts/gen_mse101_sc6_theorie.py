"""
gen_mse101_sc6_theorie.py — 2 schémas de théorie pour le module 6 (diagrammes de phases)
"""
import os
from plot_kit import draw_arrow, draw_dot, draw_panel_frame, draw_text, new_canvas, set_color

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BLUE, AMBER, GREEN = (0.80, 0.88, 1.0), (1.0, 0.90, 0.74), (0.80, 0.94, 0.86)


def poly(ctx, pts, col):
    ctx.new_path()
    for p in pts:
        ctx.line_to(*p)
    ctx.close_path()
    set_color(ctx, col)
    ctx.fill()


def line(ctx, pts, col="axis", lw=3, dash=None):
    ctx.save()
    ctx.new_path()
    for p in pts:
        ctx.line_to(*p)
    set_color(ctx, col)
    ctx.set_line_width(lw)
    if dash:
        ctx.set_dash(dash)
    ctx.stroke()
    ctx.restore()


def t(ctx, x, y, s, size=15, color="text", **k):
    draw_text(ctx, x, y, s, size=size, color=color, align=k.pop("align", "center"), valign="center", **k)


def lecture():
    surf, ctx = new_canvas(1480, 760, title="Lire un diagramme de phases binaire")
    # --- gauche : miscibilité totale + leviers
    draw_panel_frame(ctx, 24, 70, 704, 666, title="1. Miscibilité totale : liquidus, solidus, leviers")
    X = lambda x: 100 + 580 * x
    Y = lambda y: 640 - 500 * y
    n = [i / 100 for i in range(101)]
    liq = [(X(x), Y(0.1 + 0.8 * (1 - x**2))) for x in n]
    sol = [(X(x), Y(0.1 + 0.8 * (1 - x) ** 2)) for x in n]
    poly(ctx, liq + [(X(1), Y(1)), (X(0), Y(1))], BLUE)
    poly(ctx, sol + [(X(1), Y(0)), (X(0), Y(0))], AMBER)
    line(ctx, liq, "blue", 4)
    line(ctx, sol, "amber", 4)
    line(ctx, [(X(0), Y(1)), (X(0), Y(0)), (X(1), Y(0)), (X(1), Y(1)), (X(0), Y(1))], lw=2)
    t(ctx, X(0.78), Y(0.86), "<b>Liquide L</b>", 18)
    t(ctx, X(0.45), Y(0.10), "<b>Solide α</b>", 18)
    t(ctx, X(0.40), Y(0.515), "<b>L + α</b>", 16)
    t(ctx, X(0.52), Y(0.80), "liquidus", 15, "blue")
    t(ctx, X(0.78), Y(0.075), "solidus", 15, "amber")
    y = Y(0.1 + 0.8 * 0.64)
    for x, c in ((0.2, "amber"), (0.3, "text"), (0.6, "blue")):
        line(ctx, [(X(x), y), (X(x), Y(0))], c, 1.8, [6, 5])
    line(ctx, [(X(0), y), (X(0.2), y)], "red", 1.5, [6, 5])
    line(ctx, [(X(0.2), y), (X(0.6), y)], "red", 4)
    draw_dot(ctx, X(0.2), y, 7, "amber")
    draw_dot(ctx, X(0.3), y, 7, "text")
    draw_dot(ctx, X(0.6), y, 7, "blue")
    t(ctx, X(0) - 24, y, "<i>T</i>", 16, "red")
    t(ctx, X(0.2), Y(0) + 20, "<i>x</i><sub>S</sub>", 16, "amber")
    t(ctx, X(0.3), Y(0) + 20, "<i>x</i><sub>0</sub>", 16)
    t(ctx, X(0.6), Y(0) + 20, "<i>x</i><sub>L</sub>", 16, "blue")
    t(ctx, X(0), Y(0) + 20, "A pur", 14, "muted")
    t(ctx, X(1), Y(0) + 20, "B pur", 14, "muted")
    t(ctx, 376, 704, "part de liquide = (<i>x</i><sub>0</sub> − <i>x</i><sub>S</sub>) / (<i>x</i><sub>L</sub> − <i>x</i><sub>S</sub>)  :  le bras opposé au liquide", 15, "red")
    # --- droite : eutectique
    draw_panel_frame(ctx, 752, 70, 704, 666, title="2. Avec un eutectique : les zones et la ligne à 3 phases")
    X = lambda x: 828 + 580 * x
    a, e, b, te = 0.16, 0.55, 0.86, 0.40
    L = [(X(0), Y(0.90)), (X(e), Y(te)), (X(1), Y(0.76))]
    al = [(X(0), Y(0.90)), (X(a), Y(te)), (X(0.05), Y(0))]
    be = [(X(1), Y(0.76)), (X(b), Y(te)), (X(0.95), Y(0))]
    poly(ctx, L + [(X(1), Y(1)), (X(0), Y(1))], BLUE)
    poly(ctx, al + [(X(0), Y(0))], AMBER)
    poly(ctx, be + [(X(1), Y(0))], GREEN)
    line(ctx, L, "blue", 4)
    line(ctx, al, "amber", 4)
    line(ctx, be, "green", 4)
    line(ctx, [(X(0), Y(1)), (X(0), Y(0)), (X(1), Y(0)), (X(1), Y(1)), (X(0), Y(1))], lw=2)
    line(ctx, [(X(a), Y(te)), (X(b), Y(te))], "red", 4)
    draw_dot(ctx, X(e), Y(te), 8, "red")
    t(ctx, X(0.55), Y(0.84), "<b>L</b>", 20)
    t(ctx, X(0.05), Y(0.36), "<b>α</b>", 20)
    t(ctx, X(0.955), Y(0.36), "<b>β</b>", 20)
    t(ctx, X(0.23), Y(0.50), "<b>L + α</b>", 16)
    t(ctx, X(0.82), Y(0.49), "<b>L + β</b>", 16)
    t(ctx, X(0.50), Y(0.10), "<b>α + β</b>", 18)
    t(ctx, X(0.50), Y(0.32), "ligne horizontale = 3 phases : L, α et β", 14, "red")
    t(ctx, X(0.50), Y(0.245), "au refroidissement : L → α + β", 14, "red")
    t(ctx, X(e), Y(0.56), "point\neutectique", 14, "red")
    t(ctx, X(0), Y(0) + 20, "A pur", 14, "muted")
    t(ctx, X(1), Y(0) + 20, "B pur", 14, "muted")
    t(ctx, 1104, 704, "Coloré : 1 phase.  Blanc : 2 phases, celles de gauche et de droite.", 14)
    surf.write_to_png(os.path.join(OUT, "mse101_sc6_theorie_lecture.png"))


def invariants():
    surf, ctx = new_canvas(1480, 860, title="Les 4 invariants : regarder la forme autour de la ligne horizontale")
    cas = [
        ("Eutectique :  L → α + β", True, "L", "α", "β"),
        ("Péritectique :  L + α → β", False, "β", "L", "α"),
        ("Eutectoïde :  γ → α + β", True, "γ", "α", "β"),
        ("Péritectoïde :  α + β → γ", False, "γ", "α", "β"),
    ]
    for i, (titre, eut, mid, g, d) in enumerate(cas):
        x0, y0 = 24 + 728 * (i % 2), 70 + 392 * (i // 2)
        draw_panel_frame(ctx, x0, y0, 704, 376, title=titre)
        l, r, top, bot = x0 + 50, x0 + 654, y0 + 56, y0 + 310
        yl, xg, xm, xd = (top + bot) / 2, l + 130, (l + r) / 2, r - 130
        c = lambda p: BLUE if p == "L" else (GREEN if p == d else AMBER)
        cm = BLUE if mid == "L" else ((0.90, 0.85, 1.0))
        # phase de gauche (le liquidus du péritectique remonte vers la droite)
        gauche = [(xg + 90 if g == "L" else l + 60, top), (xg, yl), (l + 60, bot)]
        droite = [(r - 60, top), (xd, yl), (r - 60, bot)]
        poly(ctx, gauche + [(l, bot), (l, top)], c(g))
        poly(ctx, droite + [(r, bot), (r, top)], c(d))
        ym = top if eut else bot
        centre = [(xm - 105, ym), (xm, yl), (xm + 105, ym)]
        poly(ctx, centre, cm)
        for p in (gauche, droite, centre):
            line(ctx, p, "axis", 3)
        line(ctx, [(xg, yl), (xd, yl)], "red", 5)
        draw_dot(ctx, xm, yl, 8, "red")
        t(ctx, l + 38, yl, f"<b>{g}</b>", 20)
        t(ctx, r - 38, yl, f"<b>{d}</b>", 20)
        t(ctx, xm, (ym + yl) / 2 + (-22 if eut else 22), f"<b>{mid}</b>", 20)
        yc = (ym + yl) / 2
        yo = (bot + yl) / 2 if eut else (top + yl) / 2
        t(ctx, (xg + xm) / 2 - 20, yc + (12 if eut else -12), f"{g} + {mid}", 15)
        t(ctx, (xd + xm) / 2 + 20, yc + (12 if eut else -12), f"{mid} + {d}", 15)
        t(ctx, xm + (30 if g == "L" else 0), yo, f"{g} + {d}", 15)
        msg = "une phase au-dessus, en V : elle se sépare en deux" if eut else "une phase en dessous, en Λ : deux phases la forment"
        t(ctx, x0 + 352, y0 + 342, msg, 14, "red")
    surf.write_to_png(os.path.join(OUT, "mse101_sc6_theorie_invariants.png"))


if __name__ == "__main__":
    lecture()
    invariants()
