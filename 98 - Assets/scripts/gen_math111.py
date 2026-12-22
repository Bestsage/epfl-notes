"""
gen_math111.py — 4 figures scientifiques pour MATH-111 (Algèbre Linéaire)
"""
import math
import os
from plot_kit import (
    COLORS,
    PlotBox,
    draw_arrow,
    draw_dot,
    draw_legend,
    draw_panel_frame,
    draw_right_angle,
    draw_text,
    new_canvas,
    set_color,
)

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def fig1_vecteurs_propres_diag():
    W, H = 1480, 680
    surf, ctx = new_canvas(
        W,
        H,
        title="MATH-111 : Action géométrique des valeurs propres réelles vs complexes",
        subtitle="Gauche : matrice diagonalisable réelle (directions propres invariantes)  |  Droite : valeurs propres complexes (rotation-homothétie)",
    )

    # --- Panneau gauche : A = [[4, -2], [1, 1]], lambda1 = 3 (v1=(2,1)), lambda2 = 2 (v2=(1,1)) ---
    draw_panel_frame(ctx, 24, 92, 704, 564, title="Cas réel : A = [[4, −2], [1, 1]]  (λ₁ = 3, λ₂ = 2)")
    pb = PlotBox(ctx, 88, 148, 590, 445, -4.5, 4.5, -3.4, 3.4)
    pb.draw_axes(
        xticks=[-4, -2, 0, 2, 4],
        yticks=[-3, -2, -1, 0, 1, 2, 3],
        xlabel="<i>x</i><sub>1</sub>",
        ylabel="<i>x</i><sub>2</sub>",
        centered_axes=True,
    )

    # Lignes propres en pointillés
    pb.plot([-4.5, 4.5], [-2.25, 2.25], color="blue", lw=1.2, dash=[5, 5], alpha=0.5)
    pb.plot([-3.4, 3.4], [-3.4, 3.4], color="green", lw=1.2, dash=[5, 5], alpha=0.5)

    # Cercle unité et son image ellipse A(S1)
    N = 200
    cx = [math.cos(2 * math.pi * i / N) for i in range(N + 1)]
    cy = [math.sin(2 * math.pi * i / N) for i in range(N + 1)]
    ex = [4 * x - 2 * y for x, y in zip(cx, cy)]
    ey = [1 * x + 1 * y for x, y in zip(cx, cy)]

    # Remplissage léger de l'ellipse image
    pb.clip_start()
    ctx.move_to(pb.px(ex[0]), pb.py(ey[0]))
    for xv, yv in zip(ex[1:], ey[1:]):
        ctx.line_to(pb.px(xv), pb.py(yv))
    ctx.close_path()
    set_color(ctx, "purple", 0.08)
    ctx.fill()
    pb.clip_end()

    pb.plot(cx, cy, color="slate", lw=2.0, dash=[6, 4])
    pb.plot(ex, ey, color="purple", lw=2.4)

    # Vecteur propre v1 unitaire = (2,1)/sqrt(5) et Av1 = 3 v1
    s5 = math.sqrt(5)
    v1 = (2 / s5, 1 / s5)
    pb.arrow(0, 0, 3 * v1[0], 3 * v1[1], color="blue", lw=2.6, alpha=0.45)
    pb.arrow(0, 0, v1[0], v1[1], color="blue", lw=3.0)
    pb.text(v1[0], v1[1], "<b><i>v</i><sub>1</sub></b>", dx=6, dy=12, size=12, color="blue", bg_box="bg", pad=2)
    pb.text(3 * v1[0], 3 * v1[1], "<b><i>Av</i><sub>1</sub> = 3<i>v</i><sub>1</sub></b>", dx=8, dy=-12, size=12, color="blue", bg_box="bg", pad=2)

    # Vecteur propre v2 unitaire = (1,1)/sqrt(2) et Av2 = 2 v2
    s2 = math.sqrt(2)
    v2 = (1 / s2, 1 / s2)
    pb.arrow(0, 0, 2 * v2[0], 2 * v2[1], color="green", lw=2.6, alpha=0.45)
    pb.arrow(0, 0, v2[0], v2[1], color="green", lw=3.0)
    pb.text(v2[0], v2[1], "<b><i>v</i><sub>2</sub></b>", dx=-24, dy=-18, size=12, color="green", bg_box="bg", pad=2)
    pb.text(2 * v2[0], 2 * v2[1], "<b><i>Av</i><sub>2</sub> = 2<i>v</i><sub>2</sub></b>", dx=-12, dy=-22, size=12, color="green", bg_box="bg", pad=2)

    # Vecteur quelconque x = (0, 1) -> Ax = (-2, 1) (tourne !)
    pb.arrow(0, 0, 0, 1, color="red", lw=2.6)
    pb.arrow(0, 0, -2, 1, color="red", lw=2.6, dash=[5, 4])
    pb.text(0, 1, "<b><i>x</i></b>", dx=-20, dy=-8, size=12, color="red", bg_box="bg", pad=2)
    pb.text(-2, 1, "<b><i>Ax</i> (tourne)</b>", dx=-16, dy=-22, size=12, color="red", align="center", bg_box="bg", pad=2)

    draw_legend(
        ctx,
        102,
        498,
        [
            ("Cercle unité ‖<i>x</i>‖ = 1", "slate", "dash"),
            ("Image <i>A</i>(S¹)", "purple", "line"),
            ("Directions propres (invariantes)", "blue", "line"),
        ],
        font_size=10.5,
    )

    # --- Panneau droit : Valeurs propres complexes C = [[a, -b], [b, a]] (a=1.12, b=0.48, r=1.22, phi=23 deg) ---
    draw_panel_frame(ctx, 752, 92, 704, 564, title="Cas complexe : C = r · R(φ)  (λ = a ± bi, aucune droite invariante)")
    pb2 = PlotBox(ctx, 816, 148, 590, 445, -3.5, 3.5, -2.7, 2.7)
    pb2.draw_axes(
        xticks=[-3, -2, -1, 0, 1, 2, 3],
        yticks=[-2, -1, 0, 1, 2],
        xlabel="<i>u</i><sub>1</sub>",
        ylabel="<i>u</i><sub>2</sub>",
        centered_axes=True,
    )

    # Spirale d'itérations C^k x0
    r_fac = 1.22
    phi = math.radians(34)
    r0_c = 0.95
    t_vals = [i * 0.04 for i in range(130)]
    sx = [(r_fac ** t) * math.cos(phi * t) * r0_c for t in t_vals]
    sy = [(r_fac ** t) * math.sin(phi * t) * r0_c for t in t_vals]
    pb2.plot(sx, sy, color="cyan", lw=2.0, dash=[6, 4], alpha=0.8)

    # Cercles concentriques r^k
    for rad in [r0_c, r0_c * r_fac, r0_c * r_fac**2, r0_c * r_fac**3]:
        rx = [rad * math.cos(2 * math.pi * i / 120) for i in range(121)]
        ry = [rad * math.sin(2 * math.pi * i / 120) for i in range(121)]
        pb2.plot(rx, ry, color="grid", lw=1.1)

    pts = []
    cols = ["blue", "purple", "amber", "red", "green"]
    labels = ["<i>x</i><sub>0</sub>", "<i>Cx</i><sub>0</sub>", "<i>C</i>²<i>x</i><sub>0</sub>", "<i>C</i>³<i>x</i><sub>0</sub>", "<i>C</i>⁴<i>x</i><sub>0</sub>"]
    for k in range(5):
        rad = r0_c * (r_fac ** k)
        ang = k * phi
        vx, vy = rad * math.cos(ang), rad * math.sin(ang)
        pts.append((vx, vy))
        pb2.arrow(0, 0, vx, vy, color=cols[k], lw=2.5)
        pb2.dot(vx, vy, r=4.2, fill=cols[k])
        offx = 12 if vx >= 0 else -38
        offy = -18 if vy >= 0 else 8
        pb2.text(vx, vy, f"<b>{labels[k]}</b>", dx=offx, dy=offy, size=11.5, color=cols[k], bg_box="bg", pad=2)

    # Arc d'angle phi entre x0 et Cx0
    ctx.save()
    ctx.new_path()
    set_color(ctx, "amber")
    ctx.set_line_width(2.2)
    ctx.arc_negative(pb2.px(0), pb2.py(0), 66, 0, -phi)
    ctx.stroke()
    ctx.restore()
    pb2.text(1.08, 0.34, "<b>φ</b>", size=13, color="amber", align="center", valign="center", bg_box="bg", pad=2)

    draw_text(
        ctx,
        1111,
        552,
        "À chaque itération : rotation d'angle <b>φ</b> et dilatation par <b>r = |λ| = √(a² + b²)</b>",
        size=11.5,
        color="slate",
        align="center",
        bg_box="bg",
        pad=5,
    )

    surf.write_to_png(os.path.join(OUT, "math111_vecteurs_propres_diag.png"))


def fig2_projection_gram_schmidt():
    W, H = 1480, 660
    surf, ctx = new_canvas(
        W,
        H,
        title="MATH-111 : Projection orthogonale & Procédé de Gram-Schmidt",
        subtitle="Gauche : décomposition orthogonale y = proj_W(y) + z (meilleure approximation)  |  Droite : orthogonalisation de {x₁, x₂}",
    )

    # --- Panneau gauche : Projection orthogonale sur plan W ---
    draw_panel_frame(ctx, 24, 92, 704, 544, title="Projection orthogonale sur un sous-espace W")

    # Plan W (parallélogramme en perspective)
    pA = (100, 490)
    pB = (490, 520)
    pC = (650, 365)
    pD = (260, 335)
    ctx.save()
    ctx.move_to(*pA)
    for pt in (pB, pC, pD):
        ctx.line_to(*pt)
    ctx.close_path()
    set_color(ctx, "blue", 0.10)
    ctx.fill_preserve()
    set_color(ctx, "blue", 0.45)
    ctx.set_line_width(1.6)
    ctx.stroke()
    ctx.restore()
    draw_text(ctx, 575, 455, "<b>Sous-espace <i>W</i></b>", size=13, color="blue", align="center")

    # Origine O dans le plan
    Ox, Oy = 265, 445
    # Base orthogonale u1, u2 dans W
    u1x, u1y = Ox + 145, Oy + 12
    u2x, u2y = Ox + 80, Oy - 72
    draw_arrow(ctx, Ox, Oy, u1x, u1y, color="slate", lw=2.0, alpha=0.8)
    draw_arrow(ctx, Ox, Oy, u2x, u2y, color="slate", lw=2.0, alpha=0.8)
    draw_text(ctx, u1x + 8, u1y - 6, "<b><i>u</i><sub>1</sub></b>", size=12, color="slate")
    draw_text(ctx, u2x + 8, u2y - 16, "<b><i>u</i><sub>2</sub></b>", size=12, color="slate")

    # Point y_hat dans W et y au-dessus
    Hx, Hy = Ox + 205, Oy - 38
    Yx, Yy = Hx, Hy - 195

    # Vecteur y
    draw_arrow(ctx, Ox, Oy, Yx, Yy, color="purple", lw=3.2)
    draw_text(ctx, (Ox + Yx) / 2 - 22, (Oy + Yy) / 2 - 20, "<b><i>y</i></b>", size=15, color="purple")

    # Projection y_hat = proj_W(y)
    draw_arrow(ctx, Ox, Oy, Hx, Hy, color="blue", lw=3.2)
    draw_text(ctx, Hx + 12, Hy - 6, "<b><i>ŷ</i> = proj<sub><i>W</i></sub>(<i>y</i>) ∈ <i>W</i></b>", size=12.5, color="blue", bg_box="bg", pad=3)

    # Composante orthogonale z = y - y_hat
    draw_arrow(ctx, Hx, Hy, Yx, Yy, color="red", lw=2.8, dash=[6, 4])
    draw_text(ctx, Yx + 14, (Hy + Yy) / 2 - 12, "<b><i>z</i> = <i>y</i> − <i>ŷ</i> ∈ <i>W</i><sup>⊥</sup></b>", size=12.5, color="red", bg_box="bg", pad=3)
    draw_text(ctx, Yx + 14, (Hy + Yy) / 2 + 12, "Distance min = ‖<i>z</i>‖", size=11, color="muted")

    # Angle droit en H
    draw_right_angle(ctx, Hx, Hy, Ox - Hx, Oy - Hy, Yx - Hx, Yy - Hy, size=14, color="red", lw=1.8)

    # Autre point w dans W pour illustrer la meilleure approximation
    Wx, Wy = Ox + 55, Oy + 38
    draw_dot(ctx, Wx, Wy, r=4.5, fill="amber")
    ctx.save()
    set_color(ctx, "amber", 0.75)
    ctx.set_line_width(1.6)
    ctx.set_dash([4, 4])
    ctx.move_to(Wx, Wy)
    ctx.line_to(Yx, Yy)
    ctx.stroke()
    ctx.restore()
    draw_text(ctx, Wx - 10, Wy + 10, "Autre <i>w</i> ∈ <i>W</i> :  ‖<i>y</i> − <i>w</i>‖ &gt; ‖<i>y</i> − <i>ŷ</i>‖", size=11, color="amber", bg_box="bg", pad=3)

    draw_dot(ctx, Ox, Oy, r=4.5, fill="text")
    draw_text(ctx, Ox - 18, Oy + 6, "<b>0</b>", size=12, color="text")

    draw_text(
        ctx,
        376,
        588,
        "Théorème de la meilleure approximation :  <b>proj<sub><i>W</i></sub>(<i>y</i>) = Σ (⟨<i>y</i>, <i>u</i><sub>i</sub>⟩ / ⟨<i>u</i><sub>i</sub>, <i>u</i><sub>i</sub>⟩) <i>u</i><sub>i</sub></b>",
        size=11.8,
        color="text",
        align="center",
        bg_box="bg",
        pad=5,
    )

    # --- Panneau droit : Gram-Schmidt étape par étape ---
    draw_panel_frame(ctx, 752, 92, 704, 544, title="Algorithme de Gram-Schmidt : {x₁, x₂} → {v₁, v₂} orthogonaux")
    pb = PlotBox(ctx, 816, 148, 590, 382, -0.6, 4.6, -0.5, 3.3)
    pb.draw_axes(
        xticks=[0, 1, 2, 3, 4],
        yticks=[0, 1, 2, 3],
        xlabel="Axe 1",
        ylabel="Axe 2",
        centered_axes=True,
    )

    # v1 = x1 = (3.5, 0.8) ; x2 = (2.2, 2.7)
    x1 = (3.5, 0.8)
    x2 = (2.2, 2.7)
    dot12 = x2[0] * x1[0] + x2[1] * x1[1]
    n1sq = x1[0] ** 2 + x1[1] ** 2
    coef = dot12 / n1sq
    proj = (coef * x1[0], coef * x1[1])
    v2 = (x2[0] - proj[0], x2[1] - proj[1])

    # Droite support de v1
    pb.plot([-0.5, 4.5], [-0.5 * x1[1] / x1[0], 4.5 * x1[1] / x1[0]], color="blue", lw=1.2, dash=[5, 5], alpha=0.45)

    # Vecteur x1 = v1
    pb.arrow(0, 0, x1[0], x1[1], color="blue", lw=3.2)
    pb.text(x1[0], x1[1], "<b><i>v</i><sub>1</sub> = <i>x</i><sub>1</sub></b>", dx=8, dy=-6, size=13, color="blue", bg_box="bg", pad=2)

    # Vecteur x2 initial
    pb.arrow(0, 0, x2[0], x2[1], color="slate", lw=2.8)
    pb.text(x2[0], x2[1], "<b><i>x</i><sub>2</sub></b>", dx=10, dy=-12, size=13, color="slate", bg_box="bg", pad=2)

    # Projection p = proj_{v1}(x2)
    pb.arrow(0, 0, proj[0], proj[1], color="amber", lw=3.0)
    pb.text(proj[0], proj[1], "<b>proj<sub><i>v</i>1</sub>(<i>x</i><sub>2</sub>)</b>", dx=6, dy=12, size=11.5, color="amber", bg_box="bg", pad=2)

    # Trait pointillé de x2 à proj (parallèle à v2)
    pb.plot([proj[0], x2[0]], [proj[1], x2[1]], color="green", lw=2.0, dash=[5, 4])
    # Trait pointillé de v2 à x2 (parallèle à proj)
    pb.plot([v2[0], x2[0]], [v2[1], x2[1]], color="amber", lw=1.6, dash=[4, 4], alpha=0.75)

    # Vecteur orthogonal v2 = x2 - proj
    pb.arrow(0, 0, v2[0], v2[1], color="green", lw=3.4)
    pb.text(v2[0], v2[1], "<b><i>v</i><sub>2</sub> = <i>x</i><sub>2</sub> − proj<sub><i>v</i>1</sub>(<i>x</i><sub>2</sub>)</b>", dx=10, dy=-14, size=12.5, color="green", bg_box="bg", pad=2)

    # Angle droit à l'origine (entre v1 et v2) et au pied de la projection
    draw_right_angle(ctx, pb.px(0), pb.py(0), pb.px(x1[0]) - pb.px(0), pb.py(x1[1]) - pb.py(0), pb.px(v2[0]) - pb.px(0), pb.py(v2[1]) - pb.py(0), size=14, color="green", lw=1.8)
    draw_right_angle(ctx, pb.px(proj[0]), pb.py(proj[1]), pb.px(0) - pb.px(proj[0]), pb.py(0) - pb.py(proj[1]), pb.px(x2[0]) - pb.px(proj[0]), pb.py(x2[1]) - pb.py(proj[1]), size=12, color="green", lw=1.6)

    draw_text(
        ctx,
        1111,
        595,
        "Étape finale (base orthonormée) :  <b><i>u</i><sub>k</sub> = <i>v</i><sub>k</sub> / ‖<i>v</i><sub>k</sub>‖</b>   ⇒   factorisation <b>A = Q R</b> avec <b>R = Q<sup>T</sup> A</b>",
        size=11.5,
        color="text",
        align="center",
        bg_box="bg",
        pad=5,
    )

    surf.write_to_png(os.path.join(OUT, "math111_projection_gram_schmidt.png"))


def fig3_moindres_carres():
    W, H = 1480, 650
    surf, ctx = new_canvas(
        W,
        H,
        title="MATH-111 : Régression linéaire au sens des moindres carrés (Least Squares)",
        subtitle="Exemple exact de l'Exercice 6 (S7–S12) : ajustement de y = β₀ + β₁ t aux 4 points expérimentaux",
    )

    # Gauche : Nuage de points, droite optimale et résidus
    draw_panel_frame(ctx, 24, 92, 820, 534, title="Ajustement dans le plan (t, y) : minimisation de Σ rᵢ²")
    pb = PlotBox(ctx, 96, 148, 710, 415, -1.6, 2.6, -0.6, 4.7)
    pb.draw_axes(
        xticks=[-1, 0, 1, 2],
        yticks=[0, 1, 2, 3, 4],
        xlabel="<i>t</i>",
        ylabel="<i>y</i>",
        centered_axes=True,
    )

    pts = [(-1, 0), (0, 1), (1, 3), (2, 4)]
    b0, b1 = 1.3, 1.4
    pb.plot([-1.4, 2.4], [b0 + b1 * (-1.4), b0 + b1 * 2.4], color="blue", lw=3.0)

    # Résidus verticaux + petits carrés visuels d'erreur
    for idx, (t, y) in enumerate(pts, 1):
        yh = b0 + b1 * t
        r = y - yh
        # Segment résidu
        pb.plot([t, t], [y, yh], color="red", lw=2.8)
        pb.dot(t, yh, r=3.5, fill="blue", stroke="bg", sw=1.0)
        pb.dot(t, y, r=6.0, fill="text", stroke="bg", sw=1.8)
        sign = "+" if r >= 0 else "−"
        lbl = f"<i>r</i><sub>{idx}</sub> = {sign}{abs(r):.1f}"
        dx = 12 if idx in (1, 3) else -74
        dy = -4 if r > 0 else 8
        pb.text(t, (y + yh) / 2, lbl, dx=dx, dy=dy, size=11, color="red", bg_box="bg", pad=2)
        pb.text(t, y, f"({t}, {y})", dx=-12 if idx == 4 else 12, dy=-22 if r >= 0 else 12, size=11, color="text")

    draw_legend(
        ctx,
        112,
        162,
        [
            ("Points mesurés (<i>t</i><sub>i</sub>, <i>y</i><sub>i</sub>)", "text", "dot"),
            ("Droite optimale : <i>y</i> = 1.3 + 1.4 <i>t</i>", "blue", "line"),
            ("Résidus verticaux <i>r</i><sub>i</sub> = <i>y</i><sub>i</sub> − <i>ŷ</i><sub>i</sub>", "red", "line"),
        ],
        font_size=11.5,
    )

    # Droite : Interprétation géométrique dans R^4 (Col(A))
    draw_panel_frame(ctx, 868, 92, 588, 534, title="Vision algébrique : équations normales Aᵀ A x* = Aᵀ b")

    # Plan Col(A)
    p1, p2, p3, p4 = (925, 425), (1255, 455), (1395, 330), (1065, 300)
    ctx.save()
    ctx.move_to(*p1)
    for pt in (p2, p3, p4):
        ctx.line_to(*pt)
    ctx.close_path()
    set_color(ctx, "blue", 0.10)
    ctx.fill_preserve()
    set_color(ctx, "blue", 0.45)
    ctx.set_line_width(1.6)
    ctx.stroke()
    ctx.restore()
    draw_text(ctx, 1300, 398, "<b>Col(<i>A</i>) ⊂ ℝ⁴</b>", size=12.5, color="blue", align="center")

    Ox, Oy = 1045, 390
    Hx, Hy = 1215, 365
    Bx, By = Hx, Hy - 165

    draw_arrow(ctx, Ox, Oy, Bx, By, color="purple", lw=3.0)
    draw_text(ctx, (Ox + Bx) / 2 - 22, (Oy + By) / 2 - 14, "<b><i>b</i></b>", size=14, color="purple")

    draw_arrow(ctx, Ox, Oy, Hx, Hy, color="blue", lw=3.0)
    draw_text(ctx, Hx + 10, Hy - 6, "<b><i>b</i>* = <i>Ax</i>*</b>", size=12.5, color="blue")

    draw_arrow(ctx, Hx, Hy, Bx, By, color="red", lw=2.6, dash=[6, 4])
    draw_text(ctx, Bx + 12, (Hy + By) / 2 - 12, "<b><i>b</i> − <i>Ax</i>* ⊥ Col(<i>A</i>)</b>", size=12, color="red")
    draw_right_angle(ctx, Hx, Hy, Ox - Hx, Oy - Hy, Bx - Hx, By - Hy, size=13, color="red", lw=1.7)
    draw_dot(ctx, Ox, Oy, r=4.2, fill="text")

    # Encadré résumé des équations
    ctx.save()
    set_color(ctx, "bg")
    ctx.rectangle(902, 476, 520, 128)
    ctx.fill_preserve()
    set_color(ctx, "border")
    ctx.set_line_width(1.2)
    ctx.stroke()
    ctx.restore()

    draw_text(
        ctx,
        920,
        488,
        "<b>Résolution algébrique :</b>\n"
        "• <i>b</i> − <i>Ax</i>* ∈ Col(<i>A</i>)<sup>⊥</sup> = Nul(<i>A</i><sup>T</sup>)  ⇒  <b><i>A</i><sup>T</sup>(<i>b</i> − <i>Ax</i>*) = 0</b>\n"
        "• Équations normales :  <b><i>A</i><sup>T</sup><i>A</i> <i>x</i>* = <i>A</i><sup>T</sup><i>b</i></b>  ⇒  β₀ = 1.3,  β₁ = 1.4\n"
        "• Erreur quadratique min :  ‖<i>b</i> − <i>Ax</i>*‖² = Σ <i>r</i><sub>i</sub>² = <b>0.20</b>",
        size=11.5,
        color="text",
    )

    surf.write_to_png(os.path.join(OUT, "math111_moindres_carres.png"))


def fig4_svd_geometrie():
    W, H = 1520, 620
    surf, ctx = new_canvas(
        W,
        H,
        title="MATH-111 : Interprétation géométrique de la SVD  (A = U Σ Vᵀ)",
        subtitle="Toute matrice A décompose son action en : (1) Rotation Vᵀ  →  (2) Étirement axial Σ (σ₁, σ₂)  →  (3) Rotation U",
    )

    # Matrice 2x2 de démo avec SVD exacte :
    # V = R(30 deg), Sigma = diag(2.2, 0.75), U = R(50 deg)
    thV = math.radians(30)
    thU = math.radians(52)
    s1, s2 = 2.15, 0.75

    def rot(x, y, ang):
        c, s = math.cos(ang), math.sin(ang)
        return c * x - s * y, s * x + c * y

    N = 180
    c_pts = [(math.cos(2 * math.pi * i / N), math.sin(2 * math.pi * i / N)) for i in range(N + 1)]

    # Etape 1 : Cercle unité + base {v1, v2}
    panels = [
        (24, "1. Espace de départ (ℝⁿ)", "Base orthonormée {v₁, v₂} de AᵀA"),
        (524, "2. Après Σ Vᵀ (alignement + étirement)", "Étirement par σ₁ = 2.15 et σ₂ = 0.75"),
        (1024, "3. Après U Σ Vᵀ = A (espace d'arrivée)", "Ellipse image d'axes σ₁ u₁ et σ₂ u₂"),
    ]
    for px0, ptitle, psub in panels:
        draw_panel_frame(ctx, px0, 92, 472, 502, title=ptitle)
        draw_text(ctx, px0 + 236, 560, psub, size=11.5, color="muted", align="center")

    # Flèches entre panneaux
    draw_arrow(ctx, 496, 330, 524, 330, color="amber", lw=3.0, head_len=10, head_w=4.5)
    draw_text(ctx, 510, 300, "<b>ΣVᵀ</b>", size=12, color="amber", align="center", bg_box="bg", pad=2)
    draw_arrow(ctx, 996, 330, 1024, 330, color="amber", lw=3.0, head_len=10, head_w=4.5)
    draw_text(ctx, 1010, 300, "<b>U</b>", size=12, color="amber", align="center", bg_box="bg", pad=2)

    # Panel 1
    pb1 = PlotBox(ctx, 64, 146, 392, 392, -2.5, 2.5, -2.5, 2.5)
    pb1.draw_axes(xticks=[-2, -1, 0, 1, 2], yticks=[-2, -1, 0, 1, 2], centered_axes=True)
    pb1.plot([p[0] for p in c_pts], [p[1] for p in c_pts], color="slate", lw=2.4)
    v1 = rot(1, 0, thV)
    v2 = rot(0, 1, thV)
    pb1.arrow(0, 0, v1[0], v1[1], color="blue", lw=3.2)
    pb1.arrow(0, 0, v2[0], v2[1], color="red", lw=3.2)
    pb1.text(v1[0], v1[1], "<b><i>v</i><sub>1</sub></b>", dx=8, dy=-6, size=13, color="blue", bg_box="bg", pad=2)
    pb1.text(v2[0], v2[1], "<b><i>v</i><sub>2</sub></b>", dx=-22, dy=-14, size=13, color="red", bg_box="bg", pad=2)
    draw_right_angle(ctx, pb1.px(0), pb1.py(0), pb1.px(v1[0]) - pb1.px(0), pb1.py(v1[1]) - pb1.py(0), pb1.px(v2[0]) - pb1.px(0), pb1.py(v2[1]) - pb1.py(0), size=12, color="muted")

    # Panel 2 : ellipse alignée sur les axes
    pb2 = PlotBox(ctx, 564, 146, 392, 392, -2.5, 2.5, -2.5, 2.5)
    pb2.draw_axes(xticks=[-2, -1, 0, 1, 2], yticks=[-2, -1, 0, 1, 2], centered_axes=True)
    e2x = [s1 * p[0] for p in c_pts]
    e2y = [s2 * p[1] for p in c_pts]
    pb2.clip_start()
    ctx.move_to(pb2.px(e2x[0]), pb2.py(e2y[0]))
    for xv, yv in zip(e2x[1:], e2y[1:]):
        ctx.line_to(pb2.px(xv), pb2.py(yv))
    ctx.close_path()
    set_color(ctx, "amber", 0.12)
    ctx.fill()
    pb2.clip_end()
    pb2.plot(e2x, e2y, color="amber", lw=2.6)
    pb2.arrow(0, 0, s1, 0, color="blue", lw=3.2)
    pb2.arrow(0, 0, 0, s2, color="red", lw=3.2)
    pb2.text(s1, 0, "<b>σ<sub>1</sub> <i>e</i><sub>1</sub></b>", dx=-26, dy=12, size=12.5, color="blue", bg_box="bg", pad=2)
    pb2.text(0, s2, "<b>σ<sub>2</sub> <i>e</i><sub>2</sub></b>", dx=10, dy=-16, size=12.5, color="red", bg_box="bg", pad=2)

    # Panel 3 : ellipse tournée par U
    pb3 = PlotBox(ctx, 1064, 146, 392, 392, -2.5, 2.5, -2.5, 2.5)
    pb3.draw_axes(xticks=[-2, -1, 0, 1, 2], yticks=[-2, -1, 0, 1, 2], centered_axes=True)
    e3 = [rot(s1 * p[0], s2 * p[1], thU) for p in c_pts]
    pb3.clip_start()
    ctx.move_to(pb3.px(e3[0][0]), pb3.py(e3[0][1]))
    for xv, yv in e3[1:]:
        ctx.line_to(pb3.px(xv), pb3.py(yv))
    ctx.close_path()
    set_color(ctx, "purple", 0.12)
    ctx.fill()
    pb3.clip_end()
    pb3.plot([p[0] for p in e3], [p[1] for p in e3], color="purple", lw=2.6)
    u1 = rot(1, 0, thU)
    u2 = rot(0, 1, thU)
    pb3.arrow(0, 0, s1 * u1[0], s1 * u1[1], color="blue", lw=3.2)
    pb3.arrow(0, 0, s2 * u2[0], s2 * u2[1], color="red", lw=3.2)
    pb3.text(s1 * u1[0], s1 * u1[1], "<b>σ<sub>1</sub> <i>u</i><sub>1</sub> = <i>Av</i><sub>1</sub></b>", dx=-12, dy=-22, size=12, color="blue", align="center", bg_box="bg", pad=2)
    pb3.text(s2 * u2[0], s2 * u2[1], "<b>σ<sub>2</sub> <i>u</i><sub>2</sub> = <i>Av</i><sub>2</sub></b>", dx=-28, dy=-18, size=12, color="red", align="center", bg_box="bg", pad=2)
    draw_right_angle(ctx, pb3.px(0), pb3.py(0), pb3.px(u1[0]) - pb3.px(0), pb3.py(u1[1]) - pb3.py(0), pb3.px(u2[0]) - pb3.px(0), pb3.py(u2[1]) - pb3.py(0), size=12, color="muted")

    surf.write_to_png(os.path.join(OUT, "math111_svd_geometrie.png"))


def run_all():
    fig1_vecteurs_propres_diag()
    fig2_projection_gram_schmidt()
    fig3_moindres_carres()
    fig4_svd_geometrie()
    print("MATH-111: 4 figures générées.")


if __name__ == "__main__":
    run_all()
