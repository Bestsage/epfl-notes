"""Figures de PHYS-101, Module 4, Exercice 5 (théorie : bille dans un anneau tournant)."""
import html
import math
import os
import re

from plot_kit import (Pango, PangoCairo, PlotBox, draw_arrow, draw_dot, draw_legend, draw_panel_frame,
                      draw_sphere, draw_text, new_canvas, set_color, COLORS)

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TH = math.radians(50)
S, C = math.sin(TH), math.cos(TH)
ER, ET = (S, C), (C, -S)  # à l'écran (y vers le bas), theta depuis le bas


_text = draw_text
DOTS = {"\u0307": 1, "\u0308": 2}


def draw_text(ctx, x, y, markup, size=13, color="text", align="left", valign="top", **kw):
    """Comme plot_kit, mais dessine à la main les points de dérivée (mal centrés par la police)."""
    markup = markup.replace("ρ</i>\u0307", "ρ\u0307</i>")
    plain, marks = "", []
    for c in html.unescape(re.sub(r"<[^>]+>", "", markup)):
        if c in DOTS:
            marks.append((len(plain) - 1, DOTS[c]))
        else:
            plain += c
    clean = re.sub("[\u0307\u0308]", "", markup)
    w, h = _text(ctx, x, y, clean, size=size, color=color, align=align, valign=valign, **kw)
    if not marks:
        return w, h
    layout = PangoCairo.create_layout(ctx)
    layout.set_font_description(Pango.FontDescription(f"Noto Sans {size}"))
    layout.set_alignment({"left": Pango.Alignment.LEFT, "center": Pango.Alignment.CENTER,
                          "right": Pango.Alignment.RIGHT}[align])
    layout.set_markup(clean)
    ox = x - {"left": 0, "center": w / 2, "right": w}[align]
    oy = y - {"top": 0, "center": h / 2, "bottom": h}[valign]
    set_color(ctx, color)
    for i, n in marks:
        r = layout.index_to_pos(len(plain[:i].encode()))
        k = Pango.SCALE
        tall = plain[i] == "θ"
        cx = ox + (r.x + r.width / 2) / k + (1.5 if tall else 0.5)
        cy = oy + r.y / k + size * (0.27 if tall else 0.55)
        for d in ([0] if n == 1 else [-0.17, 0.17]):
            ctx.new_path()
            ctx.arc(cx + d * size, cy, size * 0.095, 0, 2 * math.pi)
            ctx.fill()
    return w, h


def line(ctx, x1, y1, x2, y2, color="muted", lw=1.4, dash=None):
    ctx.save()
    set_color(ctx, color)
    ctx.set_line_width(lw)
    ctx.set_dash(dash or [])
    ctx.move_to(x1, y1)
    ctx.line_to(x2, y2)
    ctx.stroke()
    ctx.restore()


def vec(ctx, p, d, L, color, label="", dx=0, dy=0, lw=3.2, dash=None, size=14, align="left"):
    q = (p[0] + d[0] * L, p[1] + d[1] * L)
    draw_arrow(ctx, *p, *q, color=color, lw=lw, dash=dash)
    if label:
        draw_text(ctx, q[0] + dx, q[1] + dy, label, size=size, color=color, align=align, valign="center")
    return q


def ring(ctx, ox, oy, R, base=True):
    """Quart d'anneau, axe, rayon, angle ; renvoie la position de la bille."""
    line(ctx, ox, oy - 25, ox, oy + R + 25, dash=[7, 5])
    ctx.save()
    set_color(ctx, "slate", 0.55)
    ctx.set_line_width(6)
    ctx.arc(ox, oy, R, -0.12, math.pi / 2 + 0.12)
    ctx.stroke()
    set_color(ctx, "muted")
    ctx.set_line_width(1.6)
    ctx.arc(ox, oy, 42, math.pi / 2 - TH, math.pi / 2)
    ctx.stroke()
    ctx.restore()
    p = (ox + R * S, oy + R * C)
    line(ctx, ox, oy, *p)
    draw_text(ctx, ox + 26, oy + 56, "<i>θ</i>", size=15, color="slate", align="center", valign="center")
    draw_text(ctx, ox - 10, oy, "<i>O</i>", size=14, align="right", valign="center")
    if base:
        vec(ctx, p, ER, 62, "muted", "<b>e</b><sub>r</sub>", 8, 6, lw=1.6, size=13)
        vec(ctx, p, ET, 62, "muted", "<b>e</b><sub>θ</sub>", 6, -8, lw=1.6, size=13)
    return p


def bead(ctx, p):
    draw_sphere(ctx, *p, 11, COLORS["amber"])


def acceleration():
    surf, ctx = new_canvas(1480, 1060, title="D'où vient chaque terme de l'accélération",
                           subtitle="Bille sur l'anneau, θ mesuré depuis le bas")
    W, H = 708, 460
    pan = [(24, 92), (748, 92), (24, 568), (748, 568)]
    titles = ["①  −Rθ̇² <b>e</b><sub>r</sub> : la bille tourne autour de O",
              "②  −Rω² sinθ (…) : la bille tourne autour de l'axe",
              "③  Rθ̈ <b>e</b><sub>θ</sub> : la bille accélère le long du fil",
              "④  2Rωθ̇ cosθ <b>e</b><sub>φ</sub> : la bille change de cercle (Coriolis)"]
    for (x, y), t in zip(pan, titles):
        draw_panel_frame(ctx, x, y, W, H)
        draw_text(ctx, x + W / 2, y + 12, f"<b>{t}</b>", size=14, align="center")

    # 1
    x, y = pan[0]
    p = ring(ctx, x + 70, y + 95, 280, base=False)
    vec(ctx, p, ER, 62, "muted", "<b>e</b><sub>r</sub>", 8, 6, lw=1.6, size=13)
    vec(ctx, p, ET, 120, "blue", "vitesse <i>R</i>θ̇", 10, -4)
    vec(ctx, p, ER, -130, "red", "<i>R</i>θ̇²", 14, -16)
    bead(ctx, p)
    draw_text(ctx, x + 440, y + 235, "Mouvement circulaire\nordinaire, de rayon <i>R</i>.\n\nAccélération centripète,\nvers <i>O</i>, donc selon −<b>e</b><sub>r</sub>.", size=13)

    # 2
    x, y = pan[1]
    ox, oy = x + 70, y + 95
    p = ring(ctx, ox, oy, 280, base=False)
    line(ctx, ox, p[1], *p, color="purple", dash=[5, 4])
    draw_text(ctx, ox + 12, p[1] + 40, "<i>ρ</i> = <i>R</i> sin<i>θ</i>", size=13, color="purple")
    L = 150
    a = (p[0] - L, p[1])
    pr = (p[0] - ER[0] * L * S, p[1] - ER[1] * L * S)
    pt = (p[0] - ET[0] * L * C, p[1] - ET[1] * L * C)
    line(ctx, *a, *pr, color="muted", dash=[4, 4])
    line(ctx, *a, *pt, color="muted", dash=[4, 4])
    vec(ctx, p, (-1, 0), L, "red")
    draw_text(ctx, a[0] - 6, a[1] - 14, "<i>ρω</i>²", size=14, color="red", align="right", valign="center")
    vec(ctx, p, ER, -L * S, "blue")
    draw_text(ctx, pr[0] + 14, pr[1] - 14, "× sin<i>θ</i>", size=14, color="blue", valign="center")
    vec(ctx, p, ET, -L * C, "green")
    draw_text(ctx, pt[0] + 12, pt[1] + 10, "× cos<i>θ</i>", size=14, color="green", valign="center", bg_box="panel_bg")
    bead(ctx, p)
    draw_text(ctx, x + 400, y + 120, "Cercle horizontal de rayon <i>ρ</i> :\naccélération <i>ρω</i>² vers <b>l'axe</b>\n(pas vers <i>O</i>).", size=13)
    draw_text(ctx, x + 400, y + 330, "Sur −<b>e</b><sub>r</sub> :  <i>Rω</i>² sin²<i>θ</i>", size=14, color="blue")
    draw_text(ctx, x + 400, y + 362, "Sur −<b>e</b><sub>θ</sub> :  <i>Rω</i>² sin<i>θ</i> cos<i>θ</i>", size=14, color="green")

    # 3
    x, y = pan[2]
    p = ring(ctx, x + 70, y + 95, 280, base=False)
    vec(ctx, p, ER, 62, "muted", "<b>e</b><sub>r</sub>", 8, 6, lw=1.6, size=13)
    vec(ctx, p, ET, 130, "green", "<i>R</i>θ̈", 10, -4)
    bead(ctx, p)
    draw_text(ctx, x + 440, y + 235, "Longueur d'arc : <i>s</i> = <i>Rθ</i>,\ndonc s̈ = <i>R</i>θ̈.\n\nTangent au fil : c'est\nle terme qu'on cherche.", size=13)

    # 4 : vue de dessus
    x, y = pan[3]
    ox, oy = x + 180, y + 235
    draw_text(ctx, ox, y + 50, "Vue de dessus", size=12.5, color="muted", align="center")
    for r, d in ((75, [5, 4]), (135, [5, 4])):
        ctx.save()
        set_color(ctx, "purple", 0.7)
        ctx.set_line_width(1.6)
        ctx.set_dash(d)
        ctx.arc(ox, oy, r, 0, 2 * math.pi)
        ctx.stroke()
        ctx.restore()
    draw_dot(ctx, ox, oy, r=4, fill="slate")
    draw_text(ctx, ox - 10, oy - 4, "axe", size=12, color="slate", align="right", valign="center")
    line(ctx, ox, oy, ox + 135, oy)
    vec(ctx, (ox + 75, oy), (0, 1), 55, "blue", lw=3)
    vec(ctx, (ox + 135, oy), (0, 1), 99, "blue", "<i>v</i><sub>φ</sub> = <i>ωρ</i>", 8, 0)
    draw_arrow(ctx, ox + 86, oy - 14, ox + 124, oy - 14, color="amber", lw=2.6)
    draw_text(ctx, ox + 148, oy - 22, "<i>ρ</i>̇ = <i>R</i>θ̇ cos<i>θ</i>", size=13, color="amber", valign="center")
    bead(ctx, (ox + 75, oy))
    bead(ctx, (ox + 135, oy))
    draw_text(ctx, x + 440, y + 100, "En montant, <i>ρ</i> grandit.\nDeux effets <b>égaux</b> :", size=13)
    draw_text(ctx, x + 440, y + 270, "1. <i>v</i><sub>φ</sub> = <i>ωρ</i> augmente :  <i>ω</i>ρ̇\n2. la direction de ρ̇\n    tourne aussi :  <i>ω</i>ρ̇\n\nTotal : 2<i>ω</i>ρ̇ = 2<i>Rω</i>θ̇ cos<i>θ</i>", size=13)
    surf.write_to_png(os.path.join(OUT, "phys101_sc4_ex5_acceleration.png"))


def forces():
    surf, ctx = new_canvas(1480, 610, title="Les forces, et qui gagne le long du fil")
    draw_panel_frame(ctx, 24, 70, 708, 516, title="Vraies forces (vues du laboratoire)")
    draw_panel_frame(ctx, 748, 70, 708, 516, title="Vu depuis l'anneau : le duel selon <b>e</b><sub>θ</sub>")

    p = ring(ctx, 95, 160, 270, base=False)
    L = 150
    end = (p[0], p[1] + L)
    line(ctx, *end, p[0] + ER[0] * L * C, p[1] + ER[1] * L * C, dash=[4, 4])
    line(ctx, *end, p[0] - ET[0] * L * S, p[1] - ET[1] * L * S, dash=[4, 4])
    vec(ctx, p, (0, 1), L, "red", "<i>m</i><b>g</b>", 0, 16, align="center")
    vec(ctx, p, ER, L * C, "blue", "<i>mg</i> cos<i>θ</i>", 10, 8)
    vec(ctx, p, ET, -L * S, "green", "<i>mg</i> sin<i>θ</i>", -8, 14, align="right")
    vec(ctx, p, ER, -110, "purple", "|<i>N</i><sub>r</sub>|", 16, -10)
    bead(ctx, p)
    draw_text(ctx, 450, 150, "<b>N</b> est perpendiculaire au fil :\n• <i>N</i><sub>r</sub> dans le plan de l'anneau\n• <i>N</i><sub>φ</sub> perpendiculaire à la page\n• <i>N</i><sub>θ</sub> = 0 (pas de frottement)", size=13)

    p = ring(ctx, 819, 160, 270, base=False)
    F = 160
    line(ctx, p[0] + F, p[1], p[0] + ET[0] * F * C, p[1] + ET[1] * F * C, dash=[4, 4])
    vec(ctx, p, (1, 0), F, "purple", "<i>mω</i>²<i>ρ</i>", 10, 0)
    vec(ctx, p, ET, F * C, "amber", "<i>mω</i>²<i>R</i> sin<i>θ</i> cos<i>θ</i>", 8, -14)
    vec(ctx, p, (0, 1), L, "red", "<i>m</i><b>g</b>", 0, 16, align="center")
    vec(ctx, p, ET, -L * S, "green", "<i>mg</i> sin<i>θ</i>", -8, 14, align="right")
    bead(ctx, p)
    draw_text(ctx, 1130, 440, "<span foreground='#D97706'><b>Orange</b></span> : pousse vers le haut du fil\n<span foreground='#059669'><b>Vert</b></span> : ramène vers le bas\n\nÉquilibre : les deux se compensent.", size=13)
    surf.write_to_png(os.path.join(OUT, "phys101_sc4_ex5_forces.png"))


def stabilite():
    surf, ctx = new_canvas(1480, 640, title="Stable ou instable : comparer les deux effets",
                           subtitle="Flèches du bas : sens dans lequel la bille est poussée si on la lâche à cet angle")
    n = 200
    ths = [90 * i / n for i in range(n + 1)]
    for x0, k, title in ((24, 0.6, "<i>ω</i> &lt; <i>ω</i><sub>c</sub> : la gravité gagne partout"),
                         (748, 2.0, "<i>ω</i> &gt; <i>ω</i><sub>c</sub> : un nouvel équilibre <i>θ</i><sub>2</sub>")):
        draw_panel_frame(ctx, x0, 86, 708, 530, title=title)
        pb = PlotBox(ctx, x0 + 80, 135, 595, 345, 0, 90, 0, 1.5)
        pb.draw_axes(xticks=[0, 30, 60, 90], xticklabels=["0°", "30°", "60°", "90°"], yticks=[0, 0.5, 1.0],
                     ylabel="Intensité (en unités de <i>mg</i>)")
        pb.plot(ths, [math.sin(math.radians(t)) for t in ths], color="green", lw=3.2)
        pb.plot(ths, [k * math.sin(math.radians(t)) * math.cos(math.radians(t)) for t in ths], color="amber", lw=3.2)
        draw_legend(ctx, x0 + 92, 143, [("gravité : <i>mg</i> sin<i>θ</i>", "green", "line"),
                                        ("centrifuge : <i>mω</i>²<i>R</i> sin<i>θ</i> cos<i>θ</i>", "amber", "line")])
        yb = 555
        line(ctx, pb.px(0), yb, pb.px(90), yb, color="axis", lw=2)

        def push(a, b, col):
            draw_arrow(ctx, pb.px(a), yb, pb.px(b), yb, color=col, lw=4, head_len=15, head_w=7)

        if k < 1:
            for a in (22, 50, 80):
                push(a, a - 14, "green")
            draw_dot(ctx, pb.px(0), yb, r=8, fill="blue")
            draw_text(ctx, pb.px(0), yb + 14, "<i>θ</i><sub>1</sub> = 0 stable", size=13, color="blue")
        else:
            t2 = math.degrees(math.acos(1 / k))
            pb.vline(t2, color="blue", dash=[6, 4])
            draw_dot(ctx, pb.px(t2), pb.py(math.sin(math.radians(t2))), r=6, fill="blue")
            for a in (12, 36):
                push(a, a + 14, "amber")
            push(84, 70, "green")
            draw_dot(ctx, pb.px(0), yb, r=8, fill="bg", stroke="red", sw=3)
            draw_dot(ctx, pb.px(t2), yb, r=8, fill="blue")
            draw_text(ctx, pb.px(0), yb + 14, "<i>θ</i><sub>1</sub> = 0 instable", size=13, color="red")
            draw_text(ctx, pb.px(t2), yb + 14, "<i>θ</i><sub>2</sub> stable", size=13, color="blue", align="center")
    surf.write_to_png(os.path.join(OUT, "phys101_sc4_ex5_stabilite.png"))


if __name__ == "__main__":
    acceleration()
    forces()
    stabilite()
