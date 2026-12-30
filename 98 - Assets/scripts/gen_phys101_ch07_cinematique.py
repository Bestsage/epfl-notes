"""Figures de PHYS-101, chapitre VII : cinématique du solide, roulement, moments."""
import math
import os

from gen_phys101_ch07_inertie import H, OUT, PANELS, PH, PY, W, bar, cap, dim, ellipse, line
from plot_kit import draw_arrow, draw_dot, draw_panel_frame, draw_right_angle, draw_text, new_canvas, set_color


def lab(ctx, x, y, text, color="axis", size=15, align="center"):
    draw_text(ctx, x, y, text, size=size, color=color, align=align, valign="center")


def vec(ctx, p, v, color, lw=3, dash=None):
    draw_arrow(ctx, p[0], p[1], p[0] + v[0], p[1] + v[1], color=color, lw=lw, dash=dash)


def rod(ctx, a, b, width=14):
    ctx.save()
    ctx.translate(*a)
    ctx.rotate(math.atan2(b[1] - a[1], b[0] - a[0]))
    bar(ctx, 0, -width / 2, math.hypot(b[0] - a[0], b[1] - a[1]), width)
    ctx.restore()


def solide():
    surf, ctx = new_canvas(W, H, title="La vitesse des points d'un solide",
                           subtitle="Connaître la vitesse d'un point et <i>ω</i> suffit pour connaître toutes les autres")
    x, w = 24, 708
    draw_panel_frame(ctx, x, PY, w, PH, title="Vitesse de <i>A</i> + rotation autour de <i>A</i>")
    ellipse(ctx, x + 310, PY + 255, 225, 105, fill="blue", alpha=0.1)
    a, p, va, rot = (x + 190, PY + 280), (x + 420, PY + 215), (130, -18), (-29, -103)
    line(ctx, *a, *p, color="muted", dash=[6, 5])
    tip = (p[0] + va[0] + rot[0], p[1] + va[1] + rot[1])
    line(ctx, p[0] + va[0], p[1] + va[1], *tip, color="amber", dash=[4, 4])
    line(ctx, p[0] + rot[0], p[1] + rot[1], *tip, color="blue", dash=[4, 4])
    vec(ctx, a, va, "blue")
    vec(ctx, p, va, "blue")
    vec(ctx, p, rot, "amber")
    vec(ctx, p, (tip[0] - p[0], tip[1] - p[1]), "purple", lw=3.6)
    lab(ctx, a[0] + 80, a[1] + 14, "<b><i>v</i></b>(<i>A</i>)", "blue")
    lab(ctx, p[0] + va[0] + 32, p[1] + va[1], "<b><i>v</i></b>(<i>A</i>)", "blue")
    lab(ctx, p[0] + rot[0] - 45, p[1] + rot[1] + 16, "<b><i>ω</i></b> ∧ <b><i>AP</i></b>", "amber")
    lab(ctx, tip[0] + 32, tip[1], "<b><i>v</i></b>(<i>P</i>)", "purple")
    for q, t, dx, dy in ((a, "<i>A</i>", -18, 0), (p, "<i>P</i>", 6, 20)):
        draw_dot(ctx, *q, r=6, fill="axis")
        lab(ctx, q[0] + dx, q[1] + dy, t)
    cap(ctx, x, w, "<b><i>ω</i> ∧ <i>AP</i></b> est perpendiculaire à <b><i>AP</i></b>, de norme <i>ω</i>‖<b><i>AP</i></b>‖ (cas plan).\nLa distance <i>AP</i> ne change donc jamais.")

    x = 748
    draw_panel_frame(ctx, x, PY, w, PH, title="Échelle qui glisse : trouver le point de vitesse nulle")
    ox, oy, L, th = x + 235, PY + 350, 290, math.radians(35)
    X, Y = L * math.sin(th), L * math.cos(th)
    A, B, I = (ox, oy - Y), (ox + X, oy), (ox + X, oy - Y)
    G = (ox + X / 2, oy - Y / 2)
    line(ctx, ox, oy, ox, oy - 285, color="axis", lw=2.5)
    line(ctx, ox, oy, ox + 330, oy, color="axis", lw=2.5)
    rod(ctx, A, B, 10)
    for q in (A, B, G):
        line(ctx, *q, *I, color="muted", dash=[6, 5])
        r = (q[0] - I[0], q[1] - I[1])
        vec(ctx, q, (0.4 * r[1], -0.4 * r[0]), "purple")
        draw_dot(ctx, *q, r=5, fill="axis")
    draw_dot(ctx, *I, r=7, fill="red")
    lab(ctx, I[0] + 14, I[1], "<b><i>I</i></b> : vitesse nulle à cet instant", "red", align="left")
    lab(ctx, A[0] - 18, A[1], "<i>A</i>")
    lab(ctx, B[0], B[1] + 18, "<i>B</i>")
    lab(ctx, G[0] - 18, G[1] + 8, "<i>G</i>")
    lab(ctx, A[0] - 36, A[1] + 55, "<b><i>v</i></b>(<i>A</i>)", "purple")
    lab(ctx, B[0] + 122, B[1] - 16, "<b><i>v</i></b>(<i>B</i>)", "purple")
    cap(ctx, x, w, "<i>I</i> est à l'intersection des perpendiculaires aux vitesses.\nChaque point tourne autour de <i>I</i> : <i>v</i> = <i>ω</i> × (distance à <i>I</i>).")
    surf.write_to_png(os.path.join(OUT, "phys101_ch07_vitesse_solide.png"))


def roulement():
    surf, ctx = new_canvas(W, H, title="Rouler sans glisser = translation + rotation",
                           subtitle="Les deux mouvements se compensent exactement au point de contact")
    r, v = 95, 82
    pts = {"top": (0, -1), "right": (1, 0), "bot": (0, 1), "left": (-1, 0)}
    data = (("Translation : tous à <i>v</i><sub>G</sub>", 1, 0, "blue", "Tous les points ont la même vitesse."),
            ("Rotation autour de <i>G</i> : <i>Rω</i>", 0, 1, "amber", "Le bas de la roue part vers l'arrière."),
            ("Somme, avec <i>v</i><sub>G</sub> = <i>Rω</i>", 1, 1, "purple",
             "En haut : 2<i>v</i><sub>G</sub>. Au contact : 0.\nLa roue tourne à cet instant autour de <i>C</i>."))
    for (x, w), (title, t, o, col, txt) in zip(PANELS, data):
        draw_panel_frame(ctx, x, PY, w, PH, title=title)
        cx, cy = x + w / 2 - 25, PY + 215
        line(ctx, x + 40, cy + r, x + w - 40, cy + r, color="axis", lw=2.5)
        ellipse(ctx, cx, cy, r, r, fill="blue", alpha=0.1)
        if t and o:
            for q in pts.values():
                line(ctx, cx, cy + r, cx + r * q[0], cy + r * q[1], color="muted", dash=[5, 5])
        for q in list(pts.values()) + [(0, 0)]:
            p = (cx + r * q[0], cy + r * q[1])
            d = (v * (t - o * q[1]), v * o * q[0])
            if math.hypot(*d) > 1:
                vec(ctx, p, d, col)
            zero = q == (0, 1) and t and o
            draw_dot(ctx, *p, r=7 if zero else 5, fill="red" if zero else "axis")
        lab(ctx, cx - 14, cy + 16, "<i>G</i>")
        if t and o:
            lab(ctx, cx, cy + r + 20, "<b><i>C</i> : vitesse nulle</b>", "red")
        else:
            lab(ctx, cx, cy + r + 20, "<i>C</i>")
        cap(ctx, x, w, txt)
    surf.write_to_png(os.path.join(OUT, "phys101_ch07_roulement.png"))


def moment():
    surf, ctx = new_canvas(W, H, title="Le moment : une force qui fait tourner autour de <i>O</i>",
                           subtitle="Seule compte la distance entre <i>O</i> et la droite qui porte la force")
    x, w = PANELS[0]
    draw_panel_frame(ctx, x, PY, w, PH, title="Le bras de levier")
    o, p, u = (x + 110, PY + 270), (x + 300, PY + 200), (0.5, -0.866)
    k = (p[0] - o[0]) * u[0] + (p[1] - o[1]) * u[1]
    f = (p[0] - k * u[0], p[1] - k * u[1])
    line(ctx, f[0] - 18 * u[0], f[1] - 18 * u[1], *p, color="red", dash=[6, 5])
    line(ctx, *o, *p, color="muted", lw=2)
    line(ctx, *o, *f, color="green", lw=3)
    draw_right_angle(ctx, *f, o[0] - f[0], o[1] - f[1], u[0], u[1])
    vec(ctx, p, (100 * u[0], 100 * u[1]), "red")
    lab(ctx, p[0] + 72, p[1] - 70, "<b><i>F</i></b>", "red")
    lab(ctx, (o[0] + f[0]) / 2 - 12, (o[1] + f[1]) / 2 + 18, "<b><i>d</i></b>", "green")
    for q, t, dx in ((o, "<i>O</i>", -18), (p, "<i>P</i>", 20)):
        draw_dot(ctx, *q, r=6, fill="axis")
        lab(ctx, q[0] + dx, q[1], t)
    cap(ctx, x, w, "‖<b><i>M</i></b><sub>O</sub>‖ = <i>F d</i>\nSi la droite passe par <i>O</i>, le moment est nul.")

    x, w = PANELS[1]
    draw_panel_frame(ctx, x, PY, w, PH, title="Pendule pesant")
    th, L = math.radians(38), 240
    o = (x + w / 2 - 50, PY + 105)
    e = (o[0] + L * math.sin(th), o[1] + L * math.cos(th))
    g = ((o[0] + e[0]) / 2, (o[1] + e[1]) / 2)
    yb = PY + 335
    line(ctx, *o, o[0], yb, color="muted", dash=[6, 5])
    line(ctx, *g, g[0], yb, color="muted", dash=[6, 5])
    rod(ctx, o, e)
    vec(ctx, g, (0, 110), "red")
    vec(ctx, o, (-42, -50), "purple")
    lab(ctx, g[0] + 28, g[1] + 100, "<i>M</i><b><i>g</i></b>", "red")
    lab(ctx, o[0] - 30, o[1] + 8, "<b><i>R</i></b> : moment nul", "purple", align="right")
    lab(ctx, o[0] + 15, o[1] + 62, "<i>θ</i>")
    dim(ctx, o[0], yb, g[0], yb, "<i>d</i> = <i>ℓ</i> sin <i>θ</i>", dy=20, color="green")
    draw_dot(ctx, *o, r=6, fill="axis")
    draw_dot(ctx, *g, r=6, fill="axis")
    lab(ctx, o[0] + 20, o[1] - 10, "<i>O</i>")
    lab(ctx, g[0] + 20, g[1] - 10, "<i>G</i>")
    cap(ctx, x, w, "<i>OG</i> = <i>ℓ</i>. Le poids agit en <i>G</i> et ramène vers le bas :\n<i>M</i><sub>O</sub> = −<i>Mgℓ</i> sin <i>θ</i>")

    x, w = PANELS[2]
    draw_panel_frame(ctx, x, PY, w, PH, title="Les forces internes s'annulent")
    a, b, o = (x + 120, PY + 130), (x + 350, PY + 190), (x + 190, PY + 325)
    line(ctx, *a, *b, color="muted", dash=[4, 5])
    for q in (a, b):
        vec(ctx, o, (0.95 * (q[0] - o[0]), 0.95 * (q[1] - o[1])), "slate", lw=1.8)
    vec(ctx, a, (0.36 * (b[0] - a[0]), 0.36 * (b[1] - a[1])), "red")
    vec(ctx, b, (0.36 * (a[0] - b[0]), 0.36 * (a[1] - b[1])), "blue")
    lab(ctx, a[0] + 55, a[1] - 12, "<b><i>F</i></b>", "red")
    lab(ctx, b[0] - 40, b[1] - 34, "−<b><i>F</i></b>", "blue")
    for q, t, dx, dy in ((a, "<i>P</i><sub>1</sub>", -20, 0), (b, "<i>P</i><sub>2</sub>", 20, 0), (o, "<i>O</i>", 0, 20)):
        draw_dot(ctx, *q, r=6, fill="axis")
        lab(ctx, q[0] + dx, q[1] + dy, t)
    cap(ctx, x, w, "Même droite, donc même bras de levier,\nmais sens opposés : moment total nul.")
    surf.write_to_png(os.path.join(OUT, "phys101_ch07_moment.png"))


if __name__ == "__main__":
    solide()
    roulement()
    moment()
