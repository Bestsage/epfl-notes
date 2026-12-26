"""Figures de PHYS-101, Module 2, Exercice 4 (ressort qui se rompt en vol)."""
import math
import os

from plot_kit import (PlotBox, draw_arrow, draw_dot, draw_legend, draw_panel_frame,
                      draw_sphere, draw_text, new_canvas, set_color, COLORS)

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def spring(ctx, x1, y1, x2, y2, n=7, amp=10, color="slate"):
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    lead = min(8, L / 6)
    pts = [(x1, y1), (x1 + ux * lead, y1 + uy * lead)]
    for i in range(2 * n):
        s = lead + (L - 2 * lead) * (i + 0.5) / (2 * n)
        a = amp if i % 2 == 0 else -amp
        pts.append((x1 + ux * s - uy * a, y1 + uy * s + ux * a))
    pts += [(x2 - ux * lead, y2 - uy * lead), (x2, y2)]
    set_color(ctx, color)
    ctx.set_line_width(2.0)
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.stroke()


def mass(ctx, x, y, which):
    r, col = (22, "blue") if which == 1 else (15, "red")
    draw_sphere(ctx, x, y, r, COLORS[col])
    draw_text(ctx, x + r + 7, y, f"<i>m</i><sub>{which}</sub>", size=12, color=col, valign="center")


def enonce():
    surf, ctx = new_canvas(1480, 620, title="Exercice 4 : deux masses reliées par un ressort",
                           subtitle="Schéma non à l'échelle")

    # Cas général 2D (questions a et b)
    draw_panel_frame(ctx, 24, 92, 480, 504, title="a) b)  Cas général dans le plan")
    draw_arrow(ctx, 70, 545, 470, 545)
    draw_arrow(ctx, 70, 545, 70, 150)
    draw_text(ctx, 474, 552, "<i>x</i>", size=14)
    draw_text(ctx, 50, 150, "<i>y</i>", size=14)
    draw_text(ctx, 50, 552, "<i>O</i>", size=14)
    p1, p2 = (170, 270), (390, 390)
    spring(ctx, *p1, *p2, n=9)
    mass(ctx, *p1, 1)
    mass(ctx, *p2, 2)
    draw_text(ctx, 300, 300, "<i>k</i>, <i>l</i><sub>0</sub>", size=13, color="slate")
    for (x, y), lab in ((p1, "<i>m</i><sub>1</sub><i>g</i>"), (p2, "<i>m</i><sub>2</sub><i>g</i>")):
        draw_arrow(ctx, x, y + 24, x, y + 100, color="green")
        draw_text(ctx, x - 8, y + 85, lab, size=12, color="green", align="right")
    ux, uy = 0.878, 0.479
    for (x, y), s in ((p1, 1), (p2, -1)):
        draw_arrow(ctx, x + s * ux * 24, y + s * uy * 24, x + s * ux * 72, y + s * uy * 72, color="purple", lw=3)
    draw_text(ctx, 264, 200, "Ressort étiré : les forces\nélastiques rapprochent les masses", size=11.5,
              color="purple", align="center")

    # Mouvement vertical (questions c et d)
    draw_panel_frame(ctx, 520, 92, 936, 504, title="d)  Lancer vertical, dans l'ordre chronologique")
    ground = 500
    set_color(ctx, "muted")
    ctx.set_line_width(1.2)
    ctx.set_dash([6, 4])
    ctx.move_to(545, ground)
    ctx.line_to(725, ground)
    ctx.stroke()
    ctx.set_dash([])
    draw_text(ctx, 545, ground + 6, "<i>y</i> = 0 (départ, pas un sol)", size=11, color="muted")

    def speed(x, y, label):
        draw_arrow(ctx, x - 40, y + 25, x - 40, y - 35, color="amber", lw=3)
        draw_text(ctx, x - 48, y - 5, label, size=13, color="amber", align="right", valign="center")

    # 1 : ressort comprimé
    x = 640
    mass(ctx, x, ground - 22, 2)
    mass(ctx, x, ground - 40, 1)
    speed(x, ground - 40, "<i>v</i><sub>0</sub>")
    # 2 : le ressort s'étire ; 3 : extension maximale
    for x, top, bot in ((850, 300, 410), (1070, 185, 385)):
        spring(ctx, x, top, x, bot)
        mass(ctx, x, top, 1)
        mass(ctx, x, bot, 2)
    # 4 : après rupture
    x, top, bot = 1310, 215, 415
    set_color(ctx, "slate")
    ctx.set_line_width(2)
    for y0, s in ((top + 24, 1), (bot - 17, -1)):
        ctx.move_to(x, y0)
        for i in range(1, 6):
            ctx.line_to(x + (8 if i % 2 else -8), y0 + s * i * 9)
        ctx.stroke()
    mass(ctx, x, top, 1)
    mass(ctx, x, bot, 2)
    for y in (top, bot):
        draw_arrow(ctx, x - 40, y - 5, x - 40, y + 45, color="green")
        draw_text(ctx, x - 48, y + 20, "<i>g</i>", size=13, color="green", align="right", valign="center")
    draw_text(ctx, 1110, 285, "✂ rupture", size=13, color="red")

    captions = [(640, "① <i>t</i> = 0\nressort complètement comprimé,\nmême vitesse <i>v</i><sub>0</sub>"),
                (850, "② 0 &lt; <i>t</i> &lt; t̄\nl'ensemble vole et\nle ressort s'étire"),
                (1070, "③ <i>t</i> = t̄\nextension maximale :\nle ressort casse"),
                (1310, "④ <i>t</i> &gt; t̄\nchaque masse est\nen chute libre")]
    for x, txt in captions:
        draw_text(ctx, x, 528, txt, size=12, align="center")
    surf.write_to_png(os.path.join(OUT, "phys101_sc2_ex4_enonce.png"))


def corrige():
    m1, m2, k, l0, g, v0 = 3.0, 1.0, 100.0, 0.5, 10.0, 3.0
    w = math.sqrt(k * (m1 + m2) / (m1 * m2))
    tb = math.pi / w
    ts = [0.8 * i / 600 for i in range(601)]
    yg = [v0 * t - g * t * t / 2 for t in ts]
    z = [l0 * (1 - math.cos(w * min(t, tb))) for t in ts]
    y1 = [a + m2 / (m1 + m2) * b for a, b in zip(yg, z)]
    y2 = [a - m1 / (m1 + m2) * b for a, b in zip(yg, z)]

    surf, ctx = new_canvas(1100, 660, title="Exercice 4 d) : trajectoires verticales",
                           subtitle="Le centre de masse G suit une parabole ; les masses oscillent autour de G jusqu'à la rupture")
    pb = PlotBox(ctx, 100, 100, 960, 490, 0.0, 0.8, -1.6, 1.2)
    pb.draw_axes(xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8],
                 yticks=[-1.5, -1.0, -0.5, 0.0, 0.5, 1.0],
                 xlabel="Temps <i>t</i> [s]", ylabel="Altitude <i>y</i> [m]")
    pb.hline(0, color="axis", lw=1.2)
    pb.vline(tb, color="red", dash=[6, 4])
    pb.text(tb, 1.12, "rupture : t̄ ≈ 0,272 s", dx=8, size=12, color="red")
    pb.plot(ts, y1, color="blue", lw=3)
    pb.plot(ts, y2, color="red", lw=3)
    pb.plot(ts, yg, color="slate", lw=2.2, dash=[7, 5])
    t = 0.6
    g_t = v0 * t - g * t * t / 2
    pb.arrow(t, g_t - 0.75, t, g_t + 0.25, color="purple", head_len=9)
    pb.arrow(t, g_t + 0.25, t, g_t - 0.75, color="purple", head_len=9)
    pb.text(t, g_t - 0.25, "<i>y</i><sub>1</sub> − <i>y</i><sub>2</sub> = 2<i>l</i><sub>0</sub> = 1 m", dx=8,
            size=12, color="purple", valign="center", bg_box="bg")
    draw_legend(ctx, 120, 470, [("<i>y</i><sub>1</sub> (3 kg)", "blue", "line"),
                                ("<i>y</i><sub>2</sub> (1 kg)", "red", "line"),
                                ("<i>y</i><sub>G</sub> (centre de masse)", "slate", "dash")])
    surf.write_to_png(os.path.join(OUT, "phys101_sc2_ex4_trajectoires.png"))


if __name__ == "__main__":
    enonce()
    corrige()
