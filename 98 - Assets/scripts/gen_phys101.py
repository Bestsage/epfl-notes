"""
gen_phys101.py — 4 figures scientifiques pour PHYS-101 (Physique Générale I)
"""
import math
import os
import cairo
from plot_kit import (
    COLORS,
    PlotBox,
    draw_arrow,
    draw_dot,
    draw_legend,
    draw_panel_frame,
    draw_right_angle,
    draw_sphere,
    draw_text,
    new_canvas,
    set_color,
)

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def fig5_oscillateur_amorti_resonance():
    W, H = 1480, 660
    surf, ctx = new_canvas(
        W,
        H,
        title="PHYS-101 : Oscillateur harmonique amorti libre & Résonance forcée",
        subtitle="Gauche : régimes d'amortissement libre (γ vs ω₀)  |  Droite : courbe d'amplitude stationnaire selon le facteur de qualité Q",
    )

    # --- Panneau gauche : Régimes libres (w0 = 4 rad/s, x(0)=1, x'(0)=0) ---
    draw_panel_frame(ctx, 24, 92, 704, 544, title="Oscillateur amorti libre : ẍ + 2γẋ + ω₀² x = 0  (ω₀ = 4 rad/s)")
    pb = PlotBox(ctx, 94, 148, 600, 425, 0.0, 5.0, -1.05, 1.15)
    pb.draw_axes(
        xticks=[0, 1, 2, 3, 4, 5],
        yticks=[-1.0, -0.5, 0.0, 0.5, 1.0],
        xlabel="Temps <i>t</i> [s]",
        ylabel="Élongation <i>x</i>(<i>t</i>) / <i>x</i><sub>0</sub>",
    )
    pb.hline(0, color="axis", lw=1.2)

    w0 = 4.0
    ts = [i * 5.0 / 400 for i in range(401)]

    # 1. Sous-critique (gamma = 0.55 < w0)
    g1 = 0.55
    Om = math.sqrt(w0**2 - g1**2)
    y_under = [math.exp(-g1 * t) * (math.cos(Om * t) + (g1 / Om) * math.sin(Om * t)) for t in ts]
    env_p = [math.exp(-g1 * t) * math.sqrt(1 + (g1 / Om) ** 2) for t in ts]
    env_m = [-v for v in env_p]

    # 2. Critique (gamma = w0 = 4)
    y_crit = [(1 + w0 * t) * math.exp(-w0 * t) for t in ts]

    # 3. Sur-critique (gamma = 6.5 > w0)
    g3 = 6.5
    d = math.sqrt(g3**2 - w0**2)
    r1, r2 = -g3 + d, -g3 - d
    A3 = -r2 / (r1 - r2)
    B3 = r1 / (r1 - r2)
    y_over = [A3 * math.exp(r1 * t) + B3 * math.exp(r2 * t) for t in ts]

    pb.plot(ts, env_p, color="blue", lw=1.4, dash=[6, 4], alpha=0.65)
    pb.plot(ts, env_m, color="blue", lw=1.4, dash=[6, 4], alpha=0.65)
    pb.plot(ts, y_over, color="amber", lw=2.5)
    pb.plot(ts, y_crit, color="green", lw=2.5)
    pb.plot(ts, y_under, color="blue", lw=2.8)

    # Annotation enveloppe & pseudo-période
    pb.text(2.0, math.exp(-g1 * 2.0) + 0.14, "Enveloppe ±<i>e</i><sup>−γ<i>t</i></sup>", size=11, color="blue", align="center", bg_box="bg", pad=2)
    # Flèche pseudo-période T = 2pi/Om entre t=0 et premier max positif
    T_ps = 2 * math.pi / Om
    pb.arrow(0.0, 0.94, T_ps, 0.94, color="slate", lw=1.6, head_len=8, head_w=3.5)
    pb.arrow(T_ps, 0.94, 0.0, 0.94, color="slate", lw=1.6, head_len=8, head_w=3.5)
    pb.text(T_ps / 2, 1.07, "<i>T</i> = 2π / Ω", size=11, color="slate", align="center", valign="center", bg_box="bg", pad=2)

    draw_legend(
        ctx,
        420,
        432,
        [
            ("Sous-critique (γ &lt; ω₀)", "blue", "line"),
            ("Critique (γ = ω₀)", "green", "line"),
            ("Sur-critique (γ &gt; ω₀)", "amber", "line"),
        ],
        font_size=11,
    )

    # --- Panneau droit : Résonance forcée ---
    draw_panel_frame(ctx, 752, 92, 704, 544, title="Amplitude stationnaire forcée : α̂(ω) / α̂(0) en fonction de ω / ω₀")
    pb2 = PlotBox(ctx, 822, 148, 600, 425, 0.0, 2.2, 0.0, 5.5)
    pb2.draw_axes(
        xticks=[0.0, 0.5, 1.0, 1.5, 2.0],
        yticks=[0, 1, 2, 3, 4, 5],
        xlabel="Rapport de pulsations <i>ω</i> / <i>ω</i><sub>0</sub>",
        ylabel="Gain normalisé <i>α̂</i>(<i>ω</i>) / (<i>F</i><sub>0</sub> / <i>ω</i><sub>0</sub>²)",
    )
    pb2.vline(1.0, color="muted", lw=1.4, dash=[5, 5])
    pb2.text(1.0, 5.25, "<i>ω</i> = <i>ω</i><sub>0</sub>", dx=-8, size=11, color="muted", align="right", bg_box="bg", pad=2)

    us = [i * 2.2 / 440 for i in range(441)]  # u = w / w0
    curves = [
        (5.0, "red", "<i>Q</i> = 5.0  (faible amort.)"),
        (2.5, "purple", "<i>Q</i> = 2.5"),
        (1.3, "blue", "<i>Q</i> = 1.3"),
        (0.75, "green", "<i>Q</i> = 0.75 (proche critique)"),
    ]
    for Q, col, _ in curves:
        # 2*gamma/w0 = 1/Q -> gain = 1 / sqrt((1 - u^2)^2 + (u/Q)^2)
        ys = [1.0 / math.sqrt((1 - u**2) ** 2 + (u / Q) ** 2) for u in us]
        pb2.plot(us, ys, color=col, lw=2.6)
        # Marquer le pic de résonance u_r = sqrt(1 - 1/(2 Q^2)) si défini
        disc = 1.0 - 1.0 / (2.0 * Q**2)
        if disc > 0:
            ur = math.sqrt(disc)
            yr = 1.0 / math.sqrt((1 - ur**2) ** 2 + (ur / Q) ** 2)
            pb2.dot(ur, yr, r=4.2, fill=col)

    # Lieu des pics de résonance (courbe pointillée passant par les maxima)
    ur_list, yr_list = [], []
    for q_step in range(72, 550, 4):
        Q = q_step / 100.0
        disc = 1.0 - 1.0 / (2.0 * Q**2)
        if disc > 0:
            ur = math.sqrt(disc)
            yr = 1.0 / math.sqrt((1 - ur**2) ** 2 + (ur / Q) ** 2)
            if yr <= 5.4:
                ur_list.append(ur)
                yr_list.append(yr)
    pb2.plot(ur_list, yr_list, color="slate", lw=1.4, dash=[4, 4], alpha=0.8)
    pb2.text(0.72, 2.75, "<i>ω</i><sub>r</sub> = √(<i>ω</i><sub>0</sub>² − 2γ²) &lt; <i>ω</i><sub>0</sub>", size=11, color="slate", align="right", bg_box="bg", pad=3)

    draw_legend(ctx, 1145, 165, [(lbl, col, "line") for _, col, lbl in curves], font_size=11)

    surf.write_to_png(os.path.join(OUT, "phys101_oscillateur_amorti_resonance.png"))


def fig6_potentiel_stabilite_anneau():
    W, H = 1480, 660
    surf, ctx = new_canvas(
        W,
        H,
        title="PHYS-101 : Potentiel effectif, Stabilité & Bifurcation (Anneau tournant)",
        subtitle="<i>V</i><sub>eff</sub>(<i>θ</i>) / (<i>mgR</i>) = −cos(<i>θ</i>) − ½ (Ω / Ω<sub>c</sub>)² sin²(<i>θ</i>)   avec   Ω<sub>c</sub> = √(<i>g</i> / <i>R</i>)",
    )

    # Gauche : Courbes de potentiel effectif V_eff(theta)
    draw_panel_frame(ctx, 24, 92, 780, 544, title="Énergie potentielle effective <i>V</i><sub>eff</sub>(<i>θ</i>) selon Ω / Ω<sub>c</sub>")
    pb = PlotBox(ctx, 96, 148, 676, 425, -math.pi, math.pi, -1.75, 1.20)
    pb.draw_axes(
        xticks=[-math.pi, -math.pi / 2, 0, math.pi / 2, math.pi],
        xticklabels=["−π", "−π/2", "0", "+π/2", "+π"],
        yticks=[-1.5, -1.0, -0.5, 0.0, 0.5, 1.0],
        xlabel="Angle <i>θ</i> (mesuré depuis le bas de l'anneau)",
        ylabel="<i>V</i><sub>eff</sub>(<i>θ</i>) / (<i>mgR</i>)",
    )
    pb.vline(0, color="grid", lw=1.2)
    pb.hline(0, color="muted", lw=1.0, dash=[4, 4])

    thetas = [-math.pi + 2 * math.pi * i / 360 for i in range(361)]
    ratios = [
        (0.0, "slate", "Ω = 0  (pendule simple)", [6, 4]),
        (0.75, "blue", "Ω / Ω<sub>c</sub> = 0.75  (&lt; 1 : θ = 0 stable)", None),
        (1.0, "green", "Ω / Ω<sub>c</sub> = 1.00  (seuil critique)", None),
        (1.5, "red", "Ω / Ω<sub>c</sub> = 1.50  (&gt; 1 : bifurcation ±θ<sub>0</sub>)", None),
    ]
    for r, col, _, dsh in ratios:
        ys = [-math.cos(th) - 0.5 * (r**2) * (math.sin(th) ** 2) for th in thetas]
        pb.plot(thetas, ys, color=col, lw=2.6, dash=dsh)

    # Marquer les équilibres pour r = 1.5
    th0 = math.acos(1.0 / (1.5**2))
    v_th0 = -math.cos(th0) - 0.5 * (1.5**2) * (math.sin(th0) ** 2)
    pb.dot(0.0, -1.0, r=5.5, fill="bg", stroke="red", sw=2.4)  # Instable (cercle vide)
    pb.dot(th0, v_th0, r=5.5, fill="red", stroke="bg", sw=1.5)  # Stable
    pb.dot(-th0, v_th0, r=5.5, fill="red", stroke="bg", sw=1.5)  # Stable
    pb.arrow(0.0, -0.68, 0.0, -0.94, color="red", lw=1.6, head_len=7, head_w=3.2)
    pb.text(0.0, -0.46, "<b>θ = 0 : Instable</b>\n(<i>V</i>'' &lt; 0)", size=10.5, color="red", align="center", valign="center", bg_box="bg", pad=3)
    pb.text(th0 + 0.15, v_th0 - 0.14, "<b>+θ<sub>0</sub> : Stable</b> (<i>V</i>'' &gt; 0)", size=10.5, color="red", align="center", bg_box="bg", pad=2)
    pb.text(-th0 - 0.15, v_th0 - 0.14, "<b>−θ<sub>0</sub> : Stable</b>", size=10.5, color="red", align="center", bg_box="bg", pad=2)

    draw_legend(
        ctx,
        108,
        158,
        [(lbl, col, "dash" if dsh else "line") for _, col, lbl, dsh in ratios],
        font_size=10.5,
    )

    # Droite : Diagramme de bifurcation theta_0(Omega/Omega_c) + schéma anneau
    draw_panel_frame(ctx, 828, 92, 628, 544, title="Diagramme de bifurcation & Géométrie de l'anneau")

    # Haut droit : Schéma géométrique de l'anneau tournant
    cx, cy, R_px = 1005, 270, 78
    # Axe de rotation vertical
    draw_arrow(ctx, cx, cy + R_px + 20, cx, cy - R_px - 36, color="slate", lw=1.8, dash=[6, 4])
    draw_text(ctx, cx + 10, cy - R_px - 36, "<b>Axe de rotation (Ω)</b>", size=11, color="slate")
    # Flèche circulaire de rotation
    ctx.save()
    ctx.new_path()
    set_color(ctx, "purple")
    ctx.set_line_width(2.0)
    ctx.arc(cx, cy - R_px - 10, 18, 0.2 * math.pi, 1.35 * math.pi)
    ctx.stroke()
    ctx.restore()
    # Anneau
    ctx.save()
    ctx.new_path()
    set_color(ctx, "blue")
    ctx.set_line_width(4.0)
    ctx.arc(cx, cy, R_px, 0, 2 * math.pi)
    ctx.stroke()
    ctx.restore()
    # Perle à angle th = 52 deg depuis le bas
    th_vis = math.radians(52)
    bx = cx + R_px * math.sin(th_vis)
    by = cy + R_px * math.cos(th_vis)
    # Rayon & angle theta
    ctx.save()
    ctx.new_path()
    set_color(ctx, "muted")
    ctx.set_line_width(1.4)
    ctx.move_to(cx, cy)
    ctx.line_to(bx, by)
    ctx.stroke()
    ctx.new_path()
    ctx.arc(cx, cy, 28, math.pi / 2 - th_vis, math.pi / 2)
    ctx.stroke()
    ctx.restore()
    draw_text(ctx, cx + 14, cy + 36, "<b>θ</b>", size=12, color="text")
    draw_text(ctx, (cx + bx) / 2 - 14, (cy + by) / 2 - 12, "<i>R</i>", size=11.5, color="muted")
    # Forces sur la perle
    draw_arrow(ctx, bx, by, bx, by + 56, color="red", lw=2.3)
    draw_text(ctx, bx + 8, by + 40, "<i>m</i><b>g</b>", size=11.5, color="red")
    draw_arrow(ctx, bx, by, bx + 52, by, color="purple", lw=2.2, dash=[4, 3])
    draw_text(ctx, bx + 56, by - 8, "<i>F</i><sub>centrif.</sub>", size=11, color="purple")
    draw_arrow(ctx, bx, by, bx - 44 * math.sin(th_vis), by - 44 * math.cos(th_vis), color="green", lw=2.2)
    draw_text(ctx, bx - 44, by - 46, "<b>N</b>", size=11.5, color="green")
    draw_sphere(ctx, bx, by, 10, COLORS["amber"])
    draw_text(ctx, 1275, 195, "<b>Équilibre hors-axe :</b>\ncos(<i>θ</i><sub>0</sub>) = <i>g</i> / (Ω²<i>R</i>)\n\n<b>Petites oscillations :</b>\n<i>ω</i> = Ω sin(<i>θ</i><sub>0</sub>)", size=11.5, color="text", align="center", bg_box="bg", pad=8)

    # Bas droit : Courbe de bifurcation
    pb2 = PlotBox(ctx, 900, 392, 520, 192, 0.0, 2.5, -95, 95)
    pb2.draw_axes(
        xticks=[0.0, 0.5, 1.0, 1.5, 2.0, 2.5],
        yticks=[-90, -45, 0, 45, 90],
        yticklabels=["−90°", "−45°", "0°", "+45°", "+90°"],
        xlabel="Rapport Ω / Ω<sub>c</sub>",
        ylabel="<i>θ</i><sub>eq</sub>",
    )
    # Branche theta = 0 stable pour r <= 1, instable pour r > 1
    pb2.plot([0.0, 1.0], [0.0, 0.0], color="blue", lw=3.0)
    pb2.plot([1.0, 2.5], [0.0, 0.0], color="red", lw=2.4, dash=[6, 4])
    # Branches stables +- arccos(1/r^2) pour r >= 1
    rs = [1.0 + 1.5 * i / 180 for i in range(181)]
    tp = [math.degrees(math.acos(1.0 / (r**2))) for r in rs]
    tm = [-v for v in tp]
    pb2.plot(rs, tp, color="blue", lw=3.0)
    pb2.plot(rs, tm, color="blue", lw=3.0)
    pb2.dot(1.0, 0.0, r=5.0, fill="green")
    pb2.text(1.0, -30, "Ω = Ω<sub>c</sub>", size=10.5, color="green", align="center", bg_box="bg", pad=2)
    pb2.text(2.05, 58, "Stables", size=10.5, color="blue", align="center", bg_box="bg", pad=2)
    pb2.text(2.05, 14, "Instable", size=10.5, color="red", align="center", bg_box="bg", pad=2)

    surf.write_to_png(os.path.join(OUT, "phys101_potentiel_stabilite_anneau.png"))


def _proj3d(x, y, z, cx, cy, scale=140, az=math.radians(34), el=math.radians(22)):
    """Projection orthographique 3D (x vers devant-gauche, y droite, z haut)."""
    # Convention physique standard : z vertical haut, x vers avant-gauche, y vers droite
    ca, sa = math.cos(az), math.sin(az)
    ce, se = math.cos(el), math.sin(el)
    # Rotation autour de z puis inclinaison
    u = -x * sa + y * ca
    v = -x * ca * se - y * sa * se + z * ce
    return cx + u * scale, cy - v * scale


def fig7_euler_angles_gyroscope():
    W, H = 1480, 660
    surf, ctx = new_canvas(
        W,
        H,
        title="PHYS-101 : Angles d'Euler (3-1-3 : ψ, θ, φ) & Précession gyroscopique",
        subtitle="Gauche : rotations successives et ligne des nœuds  |  Droite : bilan des moments d'une toupie en précession uniforme",
    )

    # --- Panneau gauche : Repères 3-1-3 ---
    draw_panel_frame(ctx, 24, 92, 704, 544, title="Convention d'Euler 3-1-3 : Précession (ψ), Nutation (θ), Spin (φ)")
    cx, cy, sc = 376, 370, 175

    def p(v):
        return _proj3d(v[0], v[1], v[2], cx, cy, sc)

    # Plan équatorial fixe (disque gris léger)
    eq_pts = [p((math.cos(2 * math.pi * i / 120), math.sin(2 * math.pi * i / 120), 0)) for i in range(121)]
    ctx.save()
    ctx.move_to(*eq_pts[0])
    for pt in eq_pts[1:]:
        ctx.line_to(*pt)
    ctx.close_path()
    set_color(ctx, "slate", 0.07)
    ctx.fill_preserve()
    set_color(ctx, "slate", 0.35)
    ctx.set_line_width(1.2)
    ctx.stroke()
    ctx.restore()

    # Angles numériques pour l'illustration
    psi = math.radians(38)
    th = math.radians(32)
    phi = math.radians(35)

    # Repère fixe (x1, x2, x3)
    x1, x2, x3 = (1.15, 0, 0), (0, 1.15, 0), (0, 0, 1.18)
    O = p((0, 0, 0))
    for vec, lbl in [(x1, "<b><i>x̂</i><sub>1</sub></b>"), (x2, "<b><i>x̂</i><sub>2</sub></b>"), (x3, "<b><i>x̂</i><sub>3</sub> = <i>x̂</i>'<sub>3</sub></b>")]:
        Q = p(vec)
        draw_arrow(ctx, O[0], O[1], Q[0], Q[1], color="slate", lw=2.2)
        draw_text(ctx, Q[0] + 6, Q[1] - 10, lbl, size=12, color="slate", bg_box="bg", pad=2)

    # Repère intermédiaire 1 (x'1 = ligne des noeuds = x''1)
    n1 = (math.cos(psi), math.sin(psi), 0)
    n1_ext = (1.15 * n1[0], 1.15 * n1[1], 0)
    Qn1 = p(n1_ext)
    draw_arrow(ctx, O[0], O[1], Qn1[0], Qn1[1], color="blue", lw=2.8)
    draw_text(ctx, Qn1[0] + 8, Qn1[1] - 2, "<b><i>x̂</i>'<sub>1</sub> = <i>x̂</i>''<sub>1</sub></b> (Ligne des nœuds)", size=11.5, color="blue", bg_box="bg", pad=2)

    # Repère intermédiaire 2 : rotation de theta autour de n1
    # x'2 = (-sin psi, cos psi, 0)
    # x''2 = cos(th) x'2 + sin(th) x3 ; x''3 = -sin(th) x'2 + cos(th) x3
    xp2 = (-math.sin(psi), math.cos(psi), 0)
    xpp2 = (math.cos(th) * xp2[0], math.cos(th) * xp2[1], math.sin(th))
    xpp3 = (-math.sin(th) * xp2[0], -math.sin(th) * xp2[1], math.cos(th))

    # Plan incliné du solide (disque bleu pâle perpendiculaire à x''3)
    inc_pts = []
    for i in range(121):
        a = 2 * math.pi * i / 120
        vx = math.cos(a) * n1[0] + math.sin(a) * xpp2[0]
        vy = math.cos(a) * n1[1] + math.sin(a) * xpp2[1]
        vz = math.cos(a) * n1[2] + math.sin(a) * xpp2[2]
        inc_pts.append(p((0.92 * vx, 0.92 * vy, 0.92 * vz)))
    ctx.save()
    ctx.move_to(*inc_pts[0])
    for pt in inc_pts[1:]:
        ctx.line_to(*pt)
    ctx.close_path()
    set_color(ctx, "purple", 0.09)
    ctx.fill_preserve()
    set_color(ctx, "purple", 0.45)
    ctx.set_line_width(1.3)
    ctx.stroke()
    ctx.restore()

    # Axe x''3 = x'''3 (axe de symétrie du solide)
    Q3 = p((1.18 * xpp3[0], 1.18 * xpp3[1], 1.18 * xpp3[2]))
    draw_arrow(ctx, O[0], O[1], Q3[0], Q3[1], color="red", lw=3.0)
    draw_text(ctx, Q3[0] + 10, Q3[1] - 12, "<b><i>x̂</i>''<sub>3</sub> = <i>x̂</i>'''<sub>3</sub></b> (Axe solide)", size=12, color="red", bg_box="bg", pad=2)

    # Axe x'''1 dans le plan du solide (tourné de phi depuis la ligne des noeuds)
    xppp1 = tuple(math.cos(phi) * n1[i] + math.sin(phi) * xpp2[i] for i in range(3))
    Qp1 = p((1.02 * xppp1[0], 1.02 * xppp1[1], 1.02 * xppp1[2]))
    draw_arrow(ctx, O[0], O[1], Qp1[0], Qp1[1], color="green", lw=2.6)
    draw_text(ctx, Qp1[0] + 8, Qp1[1] - 6, "<b><i>x̂</i>'''<sub>1</sub></b>", size=12, color="green", bg_box="bg", pad=2)

    # Arcs des 3 angles (psi, theta, phi)
    def draw_arc_3d(u_vec, v_vec, rad, ang_max, col, label, lbl_scale=1.22):
        pts_a = []
        for i in range(41):
            a = ang_max * i / 40
            pt = tuple(rad * (math.cos(a) * u_vec[k] + math.sin(a) * v_vec[k]) for k in range(3))
            pts_a.append(p(pt))
        ctx.save()
        set_color(ctx, col)
        ctx.set_line_width(2.4)
        ctx.move_to(*pts_a[0])
        for pt in pts_a[1:]:
            ctx.line_to(*pt)
        ctx.stroke()
        ctx.restore()
        am = ang_max / 2
        lm = tuple(rad * lbl_scale * (math.cos(am) * u_vec[k] + math.sin(am) * v_vec[k]) for k in range(3))
        lp = p(lm)
        draw_text(ctx, lp[0], lp[1], f"<b>{label}</b>", size=13, color=col, align="center", valign="center", bg_box="bg", pad=2)

    draw_arc_3d((1, 0, 0), (0, 1, 0), 0.56, psi, "blue", "ψ")
    draw_arc_3d((0, 0, 1), (-xp2[0], -xp2[1], 0), 0.62, th, "red", "θ")
    draw_arc_3d(n1, xpp2, 0.54, phi, "green", "φ")

    draw_dot(ctx, O[0], O[1], r=4.5, fill="text")
    draw_text(
        ctx,
        376,
        586,
        "Dans la base intermédiaire <b><i>x̂</i>''<sub>i</sub></b> :   <b>ω<sub>solide</sub> = (θ̇,  ψ̇ sin θ,  ψ̇ cos θ + φ̇)ᵀ</b>   |   <b>ω<sub>repère</sub> = (θ̇,  ψ̇ sin θ,  ψ̇ cos θ)ᵀ</b>",
        size=10.8,
        color="text",
        align="center",
        bg_box="bg",
        pad=5,
    )

    # --- Panneau droit : Toupie / Gyroscope en précession uniforme ---
    draw_panel_frame(ctx, 752, 92, 704, 544, title="Précession gyroscopique rapide : Ω<sub>p</sub> ≈ <i>M g l</i> / (<i>I</i><sub>3</sub> <i>ω</i><sub>s</sub>)")
    gx, gy = 1105, 480

    # Sol & pivot O
    ctx.save()
    ctx.new_path()
    set_color(ctx, "slate")
    ctx.set_line_width(2.0)
    ctx.move_to(gx - 110, gy)
    ctx.line_to(gx + 110, gy)
    ctx.stroke()
    ctx.restore()
    # Axe vertical z
    draw_arrow(ctx, gx, gy, gx, gy - 320, color="slate", lw=2.0, dash=[6, 4])
    draw_text(ctx, gx - 24, gy - 322, "<b><i>x̂</i><sub>3</sub></b>", size=12, color="slate")

    # Cercle de précession en haut (ellipse perspective)
    ctx.save()
    ctx.new_path()
    set_color(ctx, "blue", 0.75)
    ctx.set_line_width(2.0)
    ctx.set_dash([5, 4])
    ctx.translate(gx, gy - 230)
    ctx.scale(1.0, 0.30)
    ctx.arc(0, 0, 132, 0, 2 * math.pi)
    ctx.stroke()
    ctx.restore()
    draw_text(ctx, gx - 140, gy - 275, "<b>Précession Ω<sub>p</sub></b>", size=12, color="blue", bg_box="bg", pad=2)

    # Tige inclinée de la toupie (angle 30 deg vers droite)
    ang_t = math.radians(30)
    L_rod = 265
    Tx = gx + L_rod * math.sin(ang_t)
    Ty = gy - L_rod * math.cos(ang_t)
    # Centre de masse G au 2/3
    Gx = gx + 165 * math.sin(ang_t)
    Gy = gy - 165 * math.cos(ang_t)

    # Disque (rotor) de la toupie centré en G, perpendiculaire à l'axe
    ctx.save()
    ctx.new_path()
    ctx.translate(Gx, Gy)
    ctx.rotate(ang_t)
    ctx.scale(1.0, 0.30)
    ctx.arc(0, 0, 88, 0, 2 * math.pi)
    set_color(ctx, "amber", 0.25)
    ctx.fill_preserve()
    set_color(ctx, "amber")
    ctx.set_line_width(2.8)
    ctx.stroke()
    ctx.restore()

    # Tige de la toupie
    ctx.save()
    ctx.new_path()
    set_color(ctx, "text")
    ctx.set_line_width(4.2)
    ctx.move_to(gx, gy)
    ctx.line_to(Tx, Ty)
    ctx.stroke()
    ctx.restore()

    # Vecteur L_O le long de l'axe (pour spin rapide)
    draw_arrow(ctx, gx, gy, Tx + 30 * math.sin(ang_t), Ty - 30 * math.cos(ang_t), color="red", lw=3.0)
    draw_text(ctx, Tx + 28, Ty - 36, "<b><i>L</i><sub>O</sub> ≈ <i>I</i><sub>3</sub> <i>ω</i><sub>s</sub> <i>x̂</i>''<sub>3</sub></b>", size=12.5, color="red", bg_box="bg", pad=3)

    # Poids Mg en G
    draw_arrow(ctx, Gx, Gy, Gx, Gy + 105, color="purple", lw=2.8)
    draw_text(ctx, Gx + 10, Gy + 78, "<b><i>M</i>g</b>", size=12.5, color="purple", bg_box="bg", pad=2)

    # Moment M_O = dL_O/dt tangent au cercle de précession
    draw_arrow(ctx, Tx, Ty, Tx - 82, Ty + 26, color="green", lw=3.0)
    draw_text(ctx, Tx - 265, Ty + 10, "<b><i>M</i><sub>O</sub> = d<i>L</i><sub>O</sub>/dt</b>\n(orthogonal à <i>L</i><sub>O</sub>)", size=11.5, color="green", bg_box="bg", pad=3)

    # Angle theta0
    ctx.save()
    ctx.new_path()
    set_color(ctx, "muted")
    ctx.set_line_width(1.6)
    ctx.arc(gx, gy, 54, -math.pi / 2, -math.pi / 2 + ang_t)
    ctx.stroke()
    ctx.restore()
    draw_text(ctx, gx + 14, gy - 72, "<b>θ<sub>0</sub></b>", size=12, color="muted")
    draw_dot(ctx, gx, gy, r=5.0, fill="text")
    draw_text(ctx, gx - 24, gy - 6, "<b>O</b>", size=12, color="text")
    draw_dot(ctx, Gx, Gy, r=5.0, fill="amber", stroke="text", sw=1.4)
    draw_text(ctx, Gx - 24, Gy - 18, "<b>G</b>", size=12, color="text")

    draw_text(
        ctx,
        1104,
        566,
        "Au lieu de faire tomber la toupie, le couple <b><i>M</i><sub>O</sub> = OG ∧ <i>M</i>g</b> fait tourner <b><i>L</i><sub>O</sub></b> horizontalement :\n"
        "<b>Ω<sub>p</sub> × <i>L</i><sub>O</sub> = <i>M</i><sub>O</sub>   ⇒   Ω<sub>p</sub> ≈ <i>M g l</i> / (<i>I</i><sub>3</sub> <i>ω</i><sub>s</sub>)</b>  (indépendant de θ<sub>0</sub>)",
        size=11.2,
        color="text",
        align="center",
        bg_box="bg",
        pad=5,
    )

    surf.write_to_png(os.path.join(OUT, "phys101_euler_angles_gyroscope.png"))


def fig8_kepler_coniques_coriolis():
    W, H = 1480, 670
    surf, ctx = new_canvas(
        W,
        H,
        title="PHYS-101 : Coniques de Kepler (Force en 1/ρ²) & Repère de Coriolis terrestre",
        subtitle="Gauche : trajectoires p/ρ = 1 + e cos(φ) selon l'excentricité e et l'énergie K  |  Droite : repère local Sud–Est–Zénith",
    )

    # --- Panneau gauche : Coniques polaires partageant le même foyer O et même paramètre p = 1.6 ---
    draw_panel_frame(ctx, 24, 92, 740, 554, title="Famille des coniques de foyer O  (p / ρ = 1 + e cos φ)")
    pb = PlotBox(ctx, 76, 146, 650, 442, -5.2, 3.0, -2.8, 2.8)
    pb.draw_axes(
        xticks=[-4, -2, 0, 2],
        yticks=[-2, -1, 0, 1, 2],
        xlabel="<i>x</i> / <i>p</i>",
        ylabel="<i>y</i> / <i>p</i>",
        centered_axes=True,
    )

    p_val = 1.4
    # 1. Cercle e = 0
    phis = [2 * math.pi * i / 360 for i in range(361)]
    pb.plot([p_val * math.cos(f) for f in phis], [p_val * math.sin(f) for f in phis], color="slate", lw=2.0, dash=[5, 4])

    # 2. Ellipse e = 0.62 + 2 secteurs d'aires égales (2e loi de Kepler !)
    e_el = 0.62
    ex = [(p_val / (1 + e_el * math.cos(f))) * math.cos(f) for f in phis]
    ey = [(p_val / (1 + e_el * math.cos(f))) * math.sin(f) for f in phis]
    # Secteur 1 près du périhélie (phi in [-0.35, 0.35]) -> petit rayon, grand angle
    # Aire exacte = 0.5 * int rho^2 dphi : ajustons le secteur à l'aphélie pour même aire visuelle
    def fill_sector(phi1, phi2, col):
        pb.clip_start()
        ctx.move_to(pb.px(0), pb.py(0))
        for k in range(61):
            f = phi1 + (phi2 - phi1) * k / 60
            r = p_val / (1 + e_el * math.cos(f))
            ctx.line_to(pb.px(r * math.cos(f)), pb.py(r * math.sin(f)))
        ctx.close_path()
        set_color(ctx, col, 0.22)
        ctx.fill_preserve()
        set_color(ctx, col, 0.65)
        ctx.set_line_width(1.2)
        ctx.stroke()
        pb.clip_end()

    fill_sector(-0.45, 0.45, "blue")
    fill_sector(math.pi - 0.085, math.pi + 0.085, "blue")
    pb.plot(ex, ey, color="blue", lw=2.8)

    # 3. Parabole e = 1.0 (phi in [-2.35, 2.35])
    phis_p = [-2.35 + 4.70 * i / 240 for i in range(241)]
    pb.plot(
        [(p_val / (1 + math.cos(f))) * math.cos(f) for f in phis_p],
        [(p_val / (1 + math.cos(f))) * math.sin(f) for f in phis_p],
        color="green",
        lw=2.6,
    )

    # 4. Hyperbole e = 1.55 (branche attractive entourant O : 1 + e cos f > 0 -> |f| < arccos(-1/e) = 2.27 rad)
    fmax = math.acos(-1.0 / 1.55) - 0.18
    phis_h = [-fmax + 2 * fmax * i / 240 for i in range(241)]
    pb.plot(
        [(p_val / (1 + 1.55 * math.cos(f))) * math.cos(f) for f in phis_h],
        [(p_val / (1 + 1.55 * math.cos(f))) * math.sin(f) for f in phis_h],
        color="red",
        lw=2.6,
    )

    # Foyer O (Soleil)
    pb.dot(0, 0, r=6.5, fill="amber", stroke="text", sw=1.5)
    pb.text(0, 0, "<b>Foyer O</b>", dx=-8, dy=12, size=11, color="amber", align="right", bg_box="bg", pad=2)
    pb.text(-2.7, 0.35, "Aires égales\nen Δ<i>t</i> égal\n(2ᵉ loi)", size=10, color="blue", align="center", bg_box="bg", pad=2)

    draw_legend(
        ctx,
        88,
        460,
        [
            ("<i>e</i> = 0 : Cercle (<i>K</i> &lt; 0)", "slate", "dash"),
            ("<i>e</i> = 0.62 : Ellipse (<i>K</i> &lt; 0, lié)", "blue", "line"),
            ("<i>e</i> = 1 : Parabole (<i>K</i> = 0, libération)", "green", "line"),
            ("<i>e</i> = 1.55 : Hyperbole (<i>K</i> &gt; 0, libre)", "red", "line"),
        ],
        font_size=10.5,
    )

    # --- Panneau droit : Terre & Repère local Sud-Est-Zénith (Coriolis) ---
    draw_panel_frame(ctx, 788, 92, 668, 554, title="Dynamique terrestre : Repère local à la latitude φ")

    Ex, Ey, Re = 1085, 362, 152
    # Sphère Terre (dégradé doux bleu-gris)
    ctx.save()
    ctx.new_path()
    pat = cairo.RadialGradient(Ex - 50, Ey - 50, 16, Ex, Ey, Re)
    pat.add_color_stop_rgb(0.0, 0.92, 0.96, 1.0)
    pat.add_color_stop_rgb(0.65, 0.78, 0.88, 0.98)
    pat.add_color_stop_rgb(1.0, 0.56, 0.70, 0.88)
    ctx.arc(Ex, Ey, Re, 0, 2 * math.pi)
    ctx.set_source(pat)
    ctx.fill_preserve()
    set_color(ctx, "blue", 0.55)
    ctx.set_line_width(1.8)
    ctx.stroke()
    ctx.restore()

    # Équateur (ellipse pointillée)
    ctx.save()
    ctx.new_path()
    set_color(ctx, "slate", 0.55)
    ctx.set_line_width(1.4)
    ctx.set_dash([5, 4])
    ctx.translate(Ex, Ey)
    ctx.scale(1.0, 0.24)
    ctx.arc(0, 0, Re, 0, 2 * math.pi)
    ctx.stroke()
    ctx.restore()
    draw_text(ctx, Ex - Re + 16, Ey + 24, "Équateur", size=10.5, color="slate")

    # Axe de rotation terrestre Nord-Sud (vecteur omega)
    draw_arrow(ctx, Ex, Ey + Re + 22, Ex, Ey - Re - 46, color="purple", lw=2.8)
    draw_text(ctx, Ex - 110, Ey - Re - 46, "<b>ω (Pôle Nord)</b>", size=12, color="purple", bg_box="bg", pad=2)

    # Point A sur le méridien droit à la latitude phi = 46.5 deg (EPFL !)
    phi_lat = math.radians(46.5)
    Ax = Ex + Re * math.cos(phi_lat)
    Ay = Ey - Re * math.sin(phi_lat)

    # Rayon OA & angle latitude phi
    ctx.save()
    ctx.new_path()
    set_color(ctx, "muted")
    ctx.set_line_width(1.5)
    ctx.move_to(Ex, Ey)
    ctx.line_to(Ax, Ay)
    ctx.move_to(Ex, Ey)
    ctx.line_to(Ex + Re, Ey)
    ctx.stroke()
    ctx.new_path()
    ctx.arc_negative(Ex, Ey, 44, 0, -phi_lat)
    ctx.stroke()
    ctx.restore()
    draw_text(ctx, Ex + 54, Ey - 26, "<b>φ</b>", size=13, color="text")

    # Repère local en A :
    zx, zy = math.cos(phi_lat), -math.sin(phi_lat)
    xx, xy = math.sin(phi_lat), math.cos(phi_lat)

    draw_arrow(ctx, Ax, Ay, Ax + 88 * zx, Ay + 88 * zy, color="red", lw=2.8)
    draw_text(ctx, Ax + 92 * zx, Ay + 92 * zy - 8, "<b><i>z</i> (Zénith)</b>", size=12, color="red", bg_box="bg", pad=2)

    draw_arrow(ctx, Ax, Ay, Ax + 88 * xx, Ay + 88 * xy, color="blue", lw=2.8)
    draw_text(ctx, Ax + 92 * xx + 4, Ay + 92 * xy - 6, "<b><i>x</i> (Sud)</b>", size=12, color="blue", bg_box="bg", pad=2)

    # y (Est) vers l'arrière-droite en perspective
    draw_arrow(ctx, Ax, Ay, Ax + 54, Ay - 12, color="green", lw=2.6, dash=[4, 3])
    draw_text(ctx, Ax + 58, Ay - 20, "<b><i>y</i> (Est, ⊗)</b>", size=12, color="green", bg_box="bg", pad=2)

    # Vecteur omega reporté en A
    draw_arrow(ctx, Ax, Ay, Ax, Ay - 82, color="purple", lw=2.4)
    draw_text(ctx, Ax + 8, Ay - 90, "<b>ω</b>", size=12, color="purple", bg_box="bg", pad=2)

    draw_dot(ctx, Ax, Ay, r=5.2, fill="amber", stroke="text", sw=1.4)
    draw_text(ctx, Ax - 58, Ay + 4, "<b>A (EPFL)</b>", size=11, color="text", bg_box="bg", pad=2)
    draw_dot(ctx, Ex, Ey, r=4.0, fill="text")
    draw_text(ctx, Ex - 18, Ey + 6, "<b>O</b>", size=11, color="text")

    # Encadré formules Coriolis
    ctx.save()
    set_color(ctx, "bg")
    ctx.rectangle(812, 542, 620, 88)
    ctx.fill_preserve()
    set_color(ctx, "border")
    ctx.set_line_width(1.2)
    ctx.stroke()
    ctx.restore()
    draw_text(
        ctx,
        1122,
        552,
        "Dans (<i>A</i>, <i>x</i><sub>Sud</sub>, <i>y</i><sub>Est</sub>, <i>z</i><sub>Zénith</sub>) :   <b>ω = (−ω cos φ,  0,  +ω sin φ)ᵀ</b>\n"
        "Accélération relative :   <b><i>a</i><sub>r</sub> = g + <i>F</i>/<i>m</i> − 2 ω ∧ <i>v</i><sub>r</sub></b>\n"
        "Effets clés : chute libre déviée vers l'<b>Est</b>  |  Pendule de Foucault : <b>Δφ = ω <i>t</i> sin φ</b>",
        size=11.3,
        color="text",
        align="center",
    )

    surf.write_to_png(os.path.join(OUT, "phys101_kepler_coniques_coriolis.png"))


def run_all():
    fig5_oscillateur_amorti_resonance()
    fig6_potentiel_stabilite_anneau()
    fig7_euler_angles_gyroscope()
    fig8_kepler_coniques_coriolis()
    print("PHYS-101: 4 figures générées.")


if __name__ == "__main__":
    run_all()
