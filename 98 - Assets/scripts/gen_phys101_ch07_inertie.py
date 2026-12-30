"""Figures de PHYS-101, chapitre VII : inertie, Steiner, découpage en tranches."""
import math
import os

from plot_kit import (draw_arrow, draw_dot, draw_panel_frame, draw_right_angle, draw_sphere, draw_text,
                      new_canvas, set_color, COLORS)

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
W, H = 1480, 560
PANELS = [(24, 466), (507, 466), (990, 466)]
PY, PH = 86, 450


def line(ctx, x1, y1, x2, y2, color="muted", lw=1.6, dash=None):
    ctx.save()
    ctx.new_path()
    set_color(ctx, color)
    ctx.set_line_width(lw)
    ctx.set_dash(dash or [])
    ctx.move_to(x1, y1)
    ctx.line_to(x2, y2)
    ctx.stroke()
    ctx.restore()


def ellipse(ctx, x, y, a, b, stroke="blue", lw=2, fill=None, alpha=0.15, dash=None):
    ctx.save()
    ctx.new_path()
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(a, b)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    if fill:
        set_color(ctx, fill, alpha)
        ctx.fill_preserve()
    set_color(ctx, stroke)
    ctx.set_line_width(lw)
    ctx.set_dash(dash or [])
    ctx.stroke()
    ctx.restore()


def ring(ctx, x, y, r, width, color, alpha=0.55):
    ctx.save()
    ctx.new_path()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    set_color(ctx, color, alpha)
    ctx.set_line_width(width)
    ctx.stroke()
    ctx.restore()


def bar(ctx, x, y, w, h, color="blue", alpha=0.25):
    ctx.save()
    ctx.new_path()
    ctx.rectangle(x, y, w, h)
    set_color(ctx, color, alpha)
    ctx.fill_preserve()
    set_color(ctx, color)
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.restore()


def dim(ctx, x1, y1, x2, y2, label, dx=0, dy=-14, color="slate"):
    """Cote à double flèche."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    draw_arrow(ctx, mx, my, x1, y1, color=color, lw=1.6, head_len=9, head_w=4)
    draw_arrow(ctx, mx, my, x2, y2, color=color, lw=1.6, head_len=9, head_w=4)
    draw_text(ctx, mx + dx, my + dy, label, size=14, color=color, align="center", valign="center")


def cap(ctx, x, w, text):
    draw_text(ctx, x + w / 2, PY + PH - 62, text, size=13.5, align="center")


def idee():
    surf, ctx = new_canvas(W, H, title="L'inertie : où est la masse par rapport à l'axe ?",
                           subtitle="Chaque morceau compte pour sa masse fois sa distance à l'axe au carré")
    x, w = PANELS[0]
    draw_panel_frame(ctx, x, PY, w, PH, title="Distance à l'axe, pas à <i>O</i>")
    ax = x + 220
    line(ctx, ax, PY + 55, ax, PY + 365, color="red", lw=2.4, dash=[12, 5, 3, 5])
    draw_text(ctx, ax - 12, PY + 56, "axe Δ", size=14, color="red", align="right")
    o, p = (ax, PY + 325), (ax + 175, PY + 165)
    ellipse(ctx, ax, p[1], 175, 34, stroke="muted", lw=1.4, dash=[5, 5])
    line(ctx, *o, *p, color="muted", lw=1.8, dash=[6, 5])
    draw_text(ctx, (o[0] + p[0]) / 2 + 14, (o[1] + p[1]) / 2 + 12, "‖<i>OP</i>‖ : non", size=14, color="muted")
    draw_arrow(ctx, ax, p[1], p[0] - 13, p[1], color="green", lw=3)
    draw_right_angle(ctx, ax, p[1], 1, 0, 0, 1, size=13)
    draw_text(ctx, ax + 95, p[1] - 14, "<b><i>d</i> : oui</b>", size=15, color="green", align="center", valign="center")
    draw_sphere(ctx, *p, 13, COLORS["blue"])
    draw_text(ctx, p[0] + 20, p[1] - 10, "<i>m</i>", size=15, color="blue")
    draw_dot(ctx, *o, r=5, fill="axis")
    draw_text(ctx, o[0] - 12, o[1] - 10, "<i>O</i>", size=15, align="right")
    cap(ctx, x, w, "<i>I</i><sub>Δ</sub> = <i>m d</i>²")

    x, w = PANELS[1]
    draw_panel_frame(ctx, x, PY, w, PH, title="Même <i>M</i>, même <i>R</i>, inerties différentes")
    cy, r = PY + 205, 88
    for cx, full in ((x + 122, True), (x + w - 122, False)):
        if full:
            ellipse(ctx, cx, cy, r, r, fill="blue", alpha=0.35)
        else:
            ring(ctx, cx, cy, r - 5, 12, "blue", 0.8)
        draw_dot(ctx, cx, cy, r=5, fill="red")
        draw_text(ctx, cx, cy + r + 16, "<b>Disque plein</b>\n½ <i>MR</i>²" if full else "<b>Anneau</b>\n<i>MR</i>²",
                  size=14, align="center")
    cap(ctx, x, w, "L'anneau a toute sa masse loin de l'axe :\nil est deux fois plus dur à lancer.")

    x, w = PANELS[2]
    draw_panel_frame(ctx, x, PY, w, PH, title="Même barre, deux axes")
    bx, bl = x + 83, 300
    for by, axx, lab in ((PY + 125, bx + bl / 2, "Axe au centre : <b><i>ML</i>²/12</b>"),
                         (PY + 280, bx, "Axe au bout : <b><i>ML</i>²/3</b>")):
        bar(ctx, bx, by - 8, bl, 16)
        line(ctx, axx, by - 42, axx, by + 42, color="red", lw=2.4, dash=[12, 5, 3, 5])
        draw_dot(ctx, axx, by, r=5, fill="red")
        draw_text(ctx, x + w / 2, by + 48, lab, size=14, align="center")
    cap(ctx, x, w, "Quatre fois plus au bout :\n« l'inertie d'un corps » sans axe ne veut rien dire.")
    surf.write_to_png(os.path.join(OUT, "phys101_ch07_inertie_idee.png"))


def steiner():
    surf, ctx = new_canvas(W, H, title="Steiner : changer d'axe en passant par <i>G</i>",
                           subtitle="Les axes sont perpendiculaires à la page, donc parallèles entre eux")
    x, w = 24, 708
    draw_panel_frame(ctx, x, PY, w, PH, title="D'où vient la formule")
    gx, gy = x + 400, PY + 215
    ellipse(ctx, gx, gy, 290, 135, fill="blue", alpha=0.12)
    a, g, p = (x + 215, gy + 45), (gx, gy), (gx + 115, gy - 75)
    draw_arrow(ctx, *a, *g, color="red", lw=3)
    draw_arrow(ctx, *g, *p, color="green", lw=3)
    draw_arrow(ctx, *a, *p, color="purple", lw=2.4, dash=[8, 5])
    draw_text(ctx, (a[0] + g[0]) / 2 + 30, (a[1] + g[1]) / 2 + 36, "<b><i>AG</i></b>  (longueur <i>d</i>)", size=14, color="red", align="center", valign="center")
    draw_text(ctx, (g[0] + p[0]) / 2 + 16, (g[1] + p[1]) / 2 + 4, "<b><i>GP</i></b>", size=14, color="green")
    draw_text(ctx, (a[0] + p[0]) / 2 - 20, (a[1] + p[1]) / 2 - 22, "<b><i>AP</i></b>", size=14, color="purple", align="center", valign="center")
    for q, lab, dx, dy, col in ((a, "<i>A</i>", -18, 0, "axis"), (g, "<i>G</i>", 4, 18, "axis"), (p, "<i>P</i>, masse <i>dm</i>", 72, 4, "blue")):
        draw_dot(ctx, *q, r=6, fill=col)
        draw_text(ctx, q[0] + dx, q[1] + dy, lab, size=15, color=col, align="center", valign="center")
    cap(ctx, x, w, "<b><i>AP</i> = <i>AG</i> + <i>GP</i></b>. On élève au carré, on somme sur les masses :\n<i>I</i><sub>A</sub> = <i>I</i><sub>G</sub> + <i>Md</i>² + (double produit, nul car <i>G</i> est le centre de masse)")

    x = 748
    draw_panel_frame(ctx, x, PY, w, PH, title="De <i>A</i> à <i>B</i> : toujours deux étapes")
    by = PY + 150
    bx, bl = x + 104, 500
    bar(ctx, bx, by - 9, bl, 18)
    pts = {"A": bx, "G": bx + bl / 2, "B": bx + bl}
    for k, px in pts.items():
        draw_dot(ctx, px, by, r=7, fill="red" if k == "G" else "axis")
        draw_text(ctx, px, by - 30, f"<b><i>{k}</i></b>", size=16, align="center", valign="center", color="red" if k == "G" else "axis")
    y1 = by + 50
    draw_arrow(ctx, pts["A"], y1, pts["G"] - 8, y1, color="green", lw=3)
    draw_text(ctx, (pts["A"] + pts["G"]) / 2, y1 + 10, "− <i>M d</i><sub>A</sub>²", size=15, color="green", align="center")
    draw_arrow(ctx, pts["G"] + 8, y1, pts["B"], y1, color="green", lw=3)
    draw_text(ctx, (pts["G"] + pts["B"]) / 2, y1 + 10, "+ <i>M d</i><sub>B</sub>²", size=15, color="green", align="center")
    y2 = by + 125
    draw_arrow(ctx, pts["A"], y2, pts["B"], y2, color="red", lw=2.4, dash=[8, 5])
    draw_text(ctx, pts["G"], y2 + 10, "<b>FAUX</b> : + <i>M</i> (<i>AB</i>)² directement", size=15, color="red", align="center")
    cap(ctx, x, w, "Barre : <i>I</i><sub>A</sub> = <i>ML</i>²/3, donc <i>I</i><sub>B</sub> = <i>ML</i>²/3 − <i>ML</i>²/4 + <i>ML</i>²/4 = <i>ML</i>²/3.\nLe raccourci faux donnerait 4<i>ML</i>²/3.")
    surf.write_to_png(os.path.join(OUT, "phys101_ch07_inertie_steiner.png"))


def tranches():
    surf, ctx = new_canvas(W, H, title="Choisir le bon morceau <i>dm</i>",
                           subtitle="En orange : un morceau dont on connaît déjà l'inertie par rapport à l'axe rouge")
    cy = PY + 200
    x, w = PANELS[0]
    draw_panel_frame(ctx, x, PY, w, PH, title="Barre : un petit bout <i>dx</i>")
    bx, bl = x + 53, 360
    m = bx + bl / 2
    bar(ctx, bx, cy - 11, bl, 22)
    bar(ctx, m + 100, cy - 11, 18, 22, color="amber", alpha=0.9)
    line(ctx, m, cy - 85, m, cy + 85, color="red", lw=2.4, dash=[12, 5, 3, 5])
    dim(ctx, m, cy - 40, m + 109, cy - 40, "<i>x</i>")
    draw_text(ctx, m + 109, cy + 18, "<i>dx</i>", size=14, color="amber", align="center")
    draw_text(ctx, bx, cy + 18, "−<i>L</i>/2", size=13, color="muted", align="center")
    draw_text(ctx, bx + bl, cy + 18, "<i>L</i>/2", size=13, color="muted", align="center")
    cap(ctx, x, w, "<i>dm</i> = (<i>M</i>/<i>L</i>) <i>dx</i>\n<i>dI</i> = <i>x</i>² <i>dm</i>")

    x, w = PANELS[1]
    draw_panel_frame(ctx, x, PY, w, PH, title="Disque : un anneau d'épaisseur <i>dρ</i>")
    cx, r = x + w / 2, 135
    ellipse(ctx, cx, cy, r, r, fill="blue", alpha=0.2)
    ring(ctx, cx, cy, 88, 14, "amber", 0.9)
    draw_arrow(ctx, cx, cy, cx + 81 * math.cos(0.6), cy - 81 * math.sin(0.6), color="slate", lw=2)
    draw_text(ctx, cx + 22, cy - 34, "<i>ρ</i>", size=15, color="slate", align="center", valign="center")
    draw_arrow(ctx, cx, cy, cx - r, cy, color="blue", lw=2)
    draw_text(ctx, cx - 40, cy + 12, "<i>R</i>", size=15, color="blue", align="center", valign="center")
    draw_dot(ctx, cx, cy, r=6, fill="red")
    cap(ctx, x, w, "<i>dm</i> = (<i>M</i>/<i>πR</i>²) 2<i>πρ dρ</i>\n<i>dI</i> = <i>ρ</i>² <i>dm</i>")

    x, w = PANELS[2]
    draw_panel_frame(ctx, x, PY, w, PH, title="Boule : un disque d'épaisseur <i>dz</i>")
    cx, r, z = x + w / 2, 130, 72
    rr = math.sqrt(r * r - z * z)
    ellipse(ctx, cx, cy, r, r, fill="blue", alpha=0.15)
    line(ctx, cx, cy - 155, cx, cy + 155, color="red", lw=2.4, dash=[12, 5, 3, 5])
    ellipse(ctx, cx, cy - z, rr, 17, stroke="amber", fill="amber", alpha=0.7)
    draw_arrow(ctx, cx, cy - z, cx + rr, cy - z, color="slate", lw=2)
    draw_text(ctx, cx + rr / 2, cy - z - 27, "<i>r</i>", size=15, color="slate", align="center", valign="center")
    draw_arrow(ctx, cx, cy, cx + rr, cy - z, color="blue", lw=2)
    draw_text(ctx, cx + rr / 2 + 14, cy - z / 2 + 16, "<i>R</i>", size=15, color="blue", align="center", valign="center")
    dim(ctx, cx - 16, cy, cx - 16, cy - z, "<i>z</i>", dx=-16, dy=8)
    draw_dot(ctx, cx, cy, r=5, fill="axis")
    cap(ctx, x, w, "<i>r</i>² = <i>R</i>² − <i>z</i>²,  <i>dm</i> = <i>μ πr</i>² <i>dz</i>\n<i>dI</i> = ½ <i>r</i>² <i>dm</i>")
    surf.write_to_png(os.path.join(OUT, "phys101_ch07_inertie_tranches.png"))


if __name__ == "__main__":
    idee()
    steiner()
    tranches()
