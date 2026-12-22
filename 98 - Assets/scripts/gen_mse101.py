"""
gen_mse101.py — 4 figures scientifiques pour MSE-101 (Science des Matériaux)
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
    draw_sphere,
    draw_text,
    new_canvas,
    set_color,
)

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def fig9_potentiel_interatomique():
    W, H = 1480, 740
    surf, ctx = new_canvas(
        W,
        H,
        title="MSE-101 : Potentiel interatomique U(r), Force F(r) & Dilatation thermique",
        subtitle="Lien direct entre le puits de potentiel atomique et les propriétés macroscopiques (<i>E</i>, <i>T</i><sub>f</sub>, α)",
    )

    # Haut : U(r) = U0 * [ (r0/r)^12 - 2 (r0/r)^6 ] (Lennard-Jones normalisé, min = -1 en r = 1)
    draw_panel_frame(ctx, 24, 92, 1432, 344, title="Énergie potentielle <i>U</i>(<i>r</i>) : profondeur <i>E</i><sub>L</sub> (<i>T</i><sub>f</sub>) et asymétrie (dilatation thermique α)")
    pb1 = PlotBox(ctx, 128, 142, 800, 250, 0.72, 2.35, -1.25, 0.85)
    pb1.draw_axes(
        xticks=[0.8, 1.0, 1.4, 1.8, 2.2],
        xticklabels=["0.8 r₀", "r₀", "1.4 r₀", "1.8 r₀", "2.2 r₀"],
        yticks=[-1.0, -0.5, 0.0, 0.5],
        yticklabels=["−<i>E</i><sub>L</sub>", "−0.5 <i>E</i><sub>L</sub>", "0", "+0.5 <i>E</i><sub>L</sub>"],
        ylabel="Énergie <i>U</i>(<i>r</i>)",
    )
    pb1.hline(0.0, color="axis", lw=1.3)
    pb1.vline(1.0, color="muted", lw=1.3, dash=[5, 4])

    rs = [0.76 + (2.35 - 0.76) * i / 400 for i in range(401)]
    u_lj = [(1.0 / r) ** 12 - 2.0 * (1.0 / r) ** 6 for r in rs]
    # Courbe comparative puits moins profond (liaison faible : min = -0.45 en r = 1.15)
    u_weak = [0.45 * ((1.15 / r) ** 12 - 2.0 * (1.15 / r) ** 6) for r in rs]

    pb1.plot(rs, u_weak, color="amber", lw=2.2, dash=[6, 4])
    pb1.plot(rs, u_lj, color="blue", lw=3.0)
    pb1.dot(1.0, -1.0, r=5.0, fill="blue")

    # Flèche profondeur E_L
    pb1.arrow(1.0, 0.0, 1.0, -1.0, color="red", lw=2.2, head_len=9, head_w=4)
    pb1.arrow(1.0, -1.0, 1.0, 0.0, color="red", lw=2.2, head_len=9, head_w=4)
    pb1.text(1.0, -0.50, "<b><i>E</i><sub>L</sub></b>", dx=-26, size=12.5, color="red", align="center", valign="center", bg_box="bg", pad=2)

    # Niveaux d'agitation thermique T1 < T2 et dérive de r_moy(T) !
    def solve_turning_points(level):
        # u^2 - 2u - level = 0 avec u = (r0/r)^6 => u = 1 +- sqrt(1 + level)
        s = math.sqrt(1.0 + level)
        u_hi = 1.0 + s  # petit r (r_min)
        u_lo = 1.0 - s  # grand r (r_max)
        return u_hi ** (-1.0 / 6.0), u_lo ** (-1.0 / 6.0)

    rmoy_pts = [(1.0, -1.0)]
    for lvl, t_lbl in [(-0.72, "<i>T</i><sub>1</sub>"), (-0.36, "<i>T</i><sub>2</sub> &gt; <i>T</i><sub>1</sub>")]:
        rmin, rmax = solve_turning_points(lvl)
        rmoy = 0.5 * (rmin + rmax)
        rmoy_pts.append((rmoy, lvl))
        pb1.plot([rmin, rmax], [lvl, lvl], color="green", lw=2.2)
        pb1.dot(rmoy, lvl, r=4.5, fill="green")
        pb1.text(rmax, lvl, f"<b>{t_lbl}</b>", dx=8, size=11, color="green", valign="center", bg_box="bg", pad=2)

    # Courbe de r_moy(T) qui penche à droite -> dilatation thermique
    pb1.plot([p[0] for p in rmoy_pts], [p[1] for p in rmoy_pts], color="green", lw=2.0, dash=[4, 3])
    pb1.text(1.38, -0.68, "<i>r</i><sub>moy</sub>(<i>T</i>) augmente\n⇒ <b>Dilatation α &gt; 0</b>", size=10.5, color="green", bg_box="bg", pad=3)

    draw_legend(
        ctx,
        558,
        152,
        [
            ("Liaison forte (grand <i>E</i><sub>L</sub>, <i>E</i> et <i>T</i><sub>f</sub> élevés)", "blue", "line"),
            ("Liaison plus faible (<i>E</i> et <i>T</i><sub>f</sub> faibles, grand α)", "amber", "dash"),
        ],
        font_size=10.5,
    )

    # Encadré pédagogique à droite du panneau haut
    ctx.save()
    set_color(ctx, "bg")
    ctx.rectangle(956, 138, 476, 282)
    ctx.fill_preserve()
    set_color(ctx, "border")
    ctx.set_line_width(1.2)
    ctx.stroke()
    ctx.restore()
    draw_text(
        ctx,
        974,
        148,
        "<b>Lecture physique de la courbe <i>U</i>(<i>r</i>) :</b>\n\n"
        "1. <b>Distance d'équilibre <i>r</i><sub>0</sub></b> : minimum de <i>U</i>(<i>r</i>),\n"
        "   où <i>F</i>(<i>r</i><sub>0</sub>) = −d<i>U</i>/d<i>r</i> = 0.\n\n"
        "2. <b>Température de fusion <i>T</i><sub>f</sub></b> : proportionnelle à\n"
        "   la profondeur du puits <b><i>E</i><sub>L</sub> = |<i>U</i>(<i>r</i><sub>0</sub>)|</b>.\n\n"
        "3. <b>Module de Young <i>E</i></b> : proportionnel à la\n"
        "   courbure <b><i>S</i><sub>0</sub> = d²<i>U</i>/d<i>r</i>²|<sub><i>r</i>0</sub> = d<i>F</i>/d<i>r</i>|<sub><i>r</i>0</sub></b>.\n\n"
        "4. <b>Dilatation α</b> : due à l'<b>asymétrie</b> du puits\n"
        "   (branche répulsive beaucoup plus raide).",
        size=11.0,
        color="text",
    )

    # Bas : Force F_ext(r) = +dU/dr alignée exactement sur le même axe r !
    draw_panel_frame(ctx, 24, 452, 1432, 264, title="Force de rappel +d<i>U</i>/d<i>r</i> : pente en <i>r</i><sub>0</sub> proportionnelle au Module de Young <i>E</i>")
    pb2 = PlotBox(ctx, 128, 496, 800, 174, 0.72, 2.35, -3.5, 4.5)
    pb2.draw_axes(
        xticks=[0.8, 1.0, 1.4, 1.8, 2.2],
        xticklabels=["0.8 r₀", "r₀", "1.4 r₀", "1.8 r₀", "2.2 r₀"],
        yticks=[-2, 0, 2, 4],
        yticklabels=["−2", "0", "+2", "+4"],
        xlabel="Distance interatomique <i>r</i>",
        ylabel="Force +d<i>U</i>/d<i>r</i>",
    )
    pb2.hline(0.0, color="axis", lw=1.3)
    pb2.vline(1.0, color="muted", lw=1.3, dash=[5, 4])
    f_scaled = [-12.0 * (1.0 / r) ** 13 + 12.0 * (1.0 / r) ** 7 for r in rs]
    pb2.plot(rs, f_scaled, color="purple", lw=2.8)
    pb2.plot([0.955, 1.045], [-72 * 0.045, 72 * 0.045], color="red", lw=2.4, dash=[5, 4])
    pb2.dot(1.0, 0.0, r=5.0, fill="red")
    pb2.text(1.08, 3.1, "<b>Pente <i>S</i><sub>0</sub> = (d²<i>U</i>/d<i>r</i>²)<sub><i>r</i>0</sub>  ∝  <i>E</i></b>", size=11.5, color="red", bg_box="bg", pad=3)
    pb2.text(1.55, 1.7, "Attraction (<i>r</i> &gt; <i>r</i><sub>0</sub>)", size=11, color="purple", bg_box="bg", pad=2)
    pb2.text(0.84, -1.65, "Répulsion\n(<i>r</i> &lt; <i>r</i><sub>0</sub>)", size=10.5, color="slate", align="center", valign="center", bg_box="bg", pad=2)

    draw_text(
        ctx,
        1196,
        556,
        "<b>Relation fondamentale :</b>\n"
        "<i>E</i> ≈ <i>S</i><sub>0</sub> / <i>r</i><sub>0</sub>\n\n"
        "Céramiques (covalent/ionique) : grand <i>S</i><sub>0</sub> ⇒ <i>E</i> ≈ 300–450 GPa\n"
        "Polymères (Van der Waals) : petit <i>S</i><sub>0</sub> ⇒ <i>E</i> ≈ 1–4 GPa",
        size=11.5,
        color="text",
        align="center",
        bg_box="bg",
        pad=8,
    )

    surf.write_to_png(os.path.join(OUT, "mse101_potentiel_interatomique.png"))


def _iso_project(x, y, z, cx, cy, scale, az=math.radians(28), el=math.radians(20)):
    ca, sa = math.cos(az), math.sin(az)
    ce, se = math.cos(el), math.sin(el)
    u = x * ca - y * sa
    v = (x * sa + y * ca) * se + z * ce
    depth = -(x * sa + y * ca) * ce + z * se  # plus grand = plus proche devant
    return cx + u * scale, cy - v * scale, depth


def _draw_cube_cell(ctx, cx, cy, scale, atoms, diag_line=None, octa_site=None):
    """Dessine un cube unité [0,1]^3 avec arêtes, diagonale de contact et sphères triées en profondeur."""
    # Centrer le cube en (0.5, 0.5, 0.5)
    def P(pt):
        return _iso_project(pt[0] - 0.5, pt[1] - 0.5, pt[2] - 0.5, cx, cy, scale)

    corners = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    edges = []
    for a in corners:
        for b in corners:
            if sum(abs(a[m] - b[m]) for m in range(3)) == 1 and a < b:
                edges.append((a, b))

    # Arêtes du cube
    ctx.save()
    set_color(ctx, "slate", 0.55)
    ctx.set_line_width(1.6)
    for a, b in edges:
        pa, pb = P(a), P(b)
        ctx.move_to(pa[0], pa[1])
        ctx.line_to(pb[0], pb[1])
    ctx.stroke()
    ctx.restore()

    # Diagonale de contact (rouge pointillé)
    if diag_line:
        p1, p2 = P(diag_line[0]), P(diag_line[1])
        ctx.save()
        set_color(ctx, "red", 0.85)
        ctx.set_line_width(2.4)
        ctx.set_dash([6, 4])
        ctx.move_to(p1[0], p1[1])
        ctx.line_to(p2[0], p2[1])
        ctx.stroke()
        ctx.restore()

    # Tri en profondeur (back-to-front)
    render_list = []
    for pos, rad, col_rgb in atoms:
        sx, sy, depth = P(pos)
        render_list.append((depth, sx, sy, rad, col_rgb))
    if octa_site:
        sx, sy, depth = P(octa_site[0])
        render_list.append((depth, sx, sy, octa_site[1], octa_site[2]))
    render_list.sort(key=lambda item: item[0])

    for _, sx, sy, rad, col_rgb in render_list:
        draw_sphere(ctx, sx, sy, rad, col_rgb)


def fig10_structures_cristallines():
    W, H = 1520, 650
    surf, ctx = new_canvas(
        W,
        H,
        title="MSE-101 : Mailles cristallines métalliques (CC, CFC, HC) & Contact atomique",
        subtitle="Nombre d'atomes par maille (<i>N</i>), coordinence (<i>Z</i><sub>c</sub>), compacité (<i>C</i>) et relation paramètre de maille <i>a</i> / rayon atomique <i>R</i>",
    )

    blue_rgb = (0.20, 0.48, 0.92)
    amber_rgb = (0.90, 0.55, 0.12)
    green_rgb = (0.10, 0.65, 0.48)
    red_rgb = (0.86, 0.22, 0.22)

    # --- 1. CC (BCC) ---
    draw_panel_frame(ctx, 24, 92, 472, 534, title="Cubique Centré (CC / BCC)")
    cc_corners = [((i, j, k), 17, blue_rgb) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    cc_center = [((0.5, 0.5, 0.5), 21, amber_rgb)]
    _draw_cube_cell(ctx, 250, 305, 190, cc_corners + cc_center, diag_line=((0, 0, 0), (1, 1, 1)))
    draw_text(ctx, 412, 224, "Contact :\ngrande diagonale\n<b><i>a</i>√3 = 4<i>R</i></b>", size=10.8, color="red", align="center", bg_box="bg", pad=3)
    draw_text(
        ctx,
        260,
        466,
        "<b><i>N</i> = 8 × ⅛ + 1 = 2 atomes</b>\n"
        "Coordinence : <b>8</b>   |   Compacité : <b>0.68</b>\n"
        "<i>a</i> = 4<i>R</i> / √3  (ex. Fe<sub>α</sub>, Cr, W, Mo)\n"
        "Transition ductile-fragile : <b>OUI</b>",
        size=11.5,
        color="text",
        align="center",
        bg_box="bg",
        pad=6,
    )

    # --- 2. CFC (FCC) + site octaédrique central ---
    draw_panel_frame(ctx, 524, 92, 472, 534, title="Cubique à Faces Centrées (CFC / FCC)")
    cfc_corners = [((i, j, k), 16, blue_rgb) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    cfc_faces = [
        ((0.5, 0.5, 0), 17, green_rgb),
        ((0.5, 0.5, 1), 17, green_rgb),
        ((0.5, 0, 0.5), 17, green_rgb),
        ((0.5, 1, 0.5), 17, green_rgb),
        ((0, 0.5, 0.5), 17, green_rgb),
        ((1, 0.5, 0.5), 17, green_rgb),
    ]
    _draw_cube_cell(
        ctx,
        748,
        305,
        190,
        cfc_corners + cfc_faces,
        diag_line=((0, 0, 0), (1, 0, 1)),
        octa_site=((0.5, 0.5, 0.5), 11, red_rgb),
    )
    draw_text(ctx, 916, 224, "Contact :\ndiagonale face\n<b><i>a</i>√2 = 4<i>R</i></b>", size=10.8, color="red", align="center", bg_box="bg", pad=3)
    draw_text(ctx, 642, 424, "Site octaédrique\n(<i>r</i><sub>i</sub> = 0.414 <i>R</i>)", size=10.5, color="red", align="center", bg_box="bg", pad=2)
    draw_text(
        ctx,
        760,
        466,
        "<b><i>N</i> = 8 × ⅛ + 6 × ½ = 4 atomes</b>\n"
        "Coordinence : <b>12</b>   |   Compacité : <b>0.74</b>\n"
        "<i>a</i> = 2√2 <i>R</i>  (ex. Al, Cu, Ni, Fe<sub>γ</sub>)\n"
        "12 systèmes denses : <b>très ductile</b>",
        size=11.5,
        color="text",
        align="center",
        bg_box="bg",
        pad=6,
    )

    # --- 3. HC (HCP) ---
    draw_panel_frame(ctx, 1024, 92, 472, 534, title="Hexagonal Compact (HC / HCP)")
    hx, hy, hsc = 1260, 315, 118
    c_ratio = 1.633

    def PH(pt):
        return _iso_project(pt[0], pt[1], pt[2] - c_ratio / 2.0, hx, hy, hsc, az=math.radians(20), el=math.radians(22))

    # Sommets hexagone z=0 (plan A) et z=c (plan A)
    hex_bot = [(math.cos(k * math.pi / 3), math.sin(k * math.pi / 3), 0.0) for k in range(6)]
    hex_top = [(math.cos(k * math.pi / 3), math.sin(k * math.pi / 3), c_ratio) for k in range(6)]
    # 3 atomes plan B (z = c/2)
    plan_B = [
        (0.577 * math.cos(math.radians(30 + 120 * k)), 0.577 * math.sin(math.radians(30 + 120 * k)), c_ratio / 2.0)
        for k in range(3)
    ]

    # Dessin arêtes du prisme hexagonal
    ctx.save()
    set_color(ctx, "slate", 0.55)
    ctx.set_line_width(1.5)
    for k in range(6):
        kn = (k + 1) % 6
        for p1, p2 in [(hex_bot[k], hex_bot[kn]), (hex_top[k], hex_top[kn]), (hex_bot[k], hex_top[k])]:
            a, b = PH(p1), PH(p2)
            ctx.move_to(a[0], a[1])
            ctx.line_to(b[0], b[1])
    ctx.stroke()
    ctx.restore()

    # Triangle du plan B en pointillés ambre
    ctx.save()
    set_color(ctx, "amber", 0.65)
    ctx.set_line_width(1.4)
    ctx.set_dash([4, 4])
    for k in range(3):
        a, b = PH(plan_B[k]), PH(plan_B[(k + 1) % 3])
        ctx.move_to(a[0], a[1])
        ctx.line_to(b[0], b[1])
    ctx.stroke()
    ctx.restore()

    hc_atoms = (
        [(p, 13, blue_rgb) for p in hex_bot]
        + [((0, 0, 0), 14, green_rgb)]
        + [(p, 13, blue_rgb) for p in hex_top]
        + [((0, 0, c_ratio), 14, green_rgb)]
        + [(p, 15, amber_rgb) for p in plan_B]
    )
    render_hc = [(PH(pos)[2], PH(pos)[0], PH(pos)[1], r, col) for pos, r, col in hc_atoms]
    render_hc.sort(key=lambda item: item[0])
    for _, sx, sy, rad, col_rgb in render_hc:
        draw_sphere(ctx, sx, sy, rad, col_rgb)

    draw_text(ctx, 1425, 222, "Plan A", size=10.5, color="blue")
    draw_text(ctx, 1425, 305, "Plan B\n(3 atomes)", size=10.5, color="amber")
    draw_text(ctx, 1425, 392, "Plan A", size=10.5, color="blue")

    draw_text(
        ctx,
        1260,
        466,
        "<b><i>N</i> = 12×⅙ + 2×½ + 3 = 6 atomes</b> (maille triple)\n"
        "Coordinence : <b>12</b>   |   Compacité : <b>0.74</b>\n"
        "<i>a</i> = 2<i>R</i>,  <i>c</i>/<i>a</i> ≈ 1.633  (ex. Mg, Zn, Ti<sub>α</sub>)\n"
        "3 systèmes principaux : <b>peu ductile</b>",
        size=11.5,
        color="text",
        align="center",
        bg_box="bg",
        pad=6,
    )

    surf.write_to_png(os.path.join(OUT, "mse101_structures_cristallines.png"))


def fig11_courbe_traction_ecrouissage():
    W, H = 1480, 660
    surf, ctx = new_canvas(
        W,
        H,
        title="MSE-101 : Essai de traction uniaxiale, Écrouissage & Classes de matériaux",
        subtitle="Gauche : contrainte nominale vs vraie, décharge élastique et striction  |  Droite : comparaison des 4 familles",
    )

    # --- Panneau gauche : Métal ductile (Hollomon K=900, n=0.22 -> striction à eps_n = 0.246, Rm = 518 MPa) ---
    draw_panel_frame(ctx, 24, 92, 810, 544, title="Courbe de traction d'un métal ductile : <i>σ</i><sub>n</sub> vs <i>σ</i><sub>v</sub> et décharge")
    pb = PlotBox(ctx, 102, 148, 700, 425, 0.0, 0.42, 0.0, 790)
    pb.draw_axes(
        xticks=[0.0, 0.1, 0.2, 0.3, 0.4],
        xticklabels=["0 %", "10 %", "20 %", "30 %", "40 %"],
        yticks=[0, 200, 400, 600, 750],
        xlabel="Déformation <i>ε</i>",
        ylabel="Contrainte <i>σ</i> [MPa]",
    )

    # Courbe nominale réaliste (pente élastique visible, puis écrouissage jusqu'à striction en 0.246, puis chute jusqu'à rupture 0.37)
    E_vis = 14000.0  # pente exagérée visuellement (pour bien voir le domaine élastique + décharge)
    sig_y = 260.0
    eps_y = sig_y / E_vis  # 0.0186
    # Avant striction (eps_n in [eps_y, 0.246]) : raccord lisse montant de 260 à 520 MPa
    en_pts, sn_pts, ev_pts, sv_pts = [0.0, eps_y], [0.0, sig_y], [0.0, eps_y], [0.0, sig_y]
    for i in range(1, 140):
        e = eps_y + (0.246 - eps_y) * i / 139.0
        u = (e - eps_y) / (0.246 - eps_y)
        sn = sig_y + (520.0 - sig_y) * (1.0 - (1.0 - u) ** 2.35)
        en_pts.append(e)
        sn_pts.append(sn)
        sv_pts.append(sn * (1.0 + e))
        ev_pts.append(math.log(1.0 + e))

    # Après striction (eps_n de 0.246 à 0.37) : nominale descend, vraie continue de monter !
    for i in range(1, 70):
        e = 0.246 + (0.37 - 0.246) * i / 69.0
        u = (e - 0.246) / (0.37 - 0.246)
        sn = 520.0 - 95.0 * (u ** 1.65)
        en_pts.append(e)
        sn_pts.append(sn)
        ev_pts.append(math.log(1.0 + 0.246) + 0.14 * u)
        sv_pts.append(520.0 * 1.246 + 115.0 * u)

    # Droite offset 0.2% (visuellement décalée à 0.015 pour lisibilité)
    pb.plot([0.015, 0.015 + 340 / E_vis], [0, 340], color="muted", lw=1.4, dash=[4, 4])

    # Cycle de décharge depuis eps = 0.14 (sn ~ 478 MPa) parallèlement à E_vis
    idx_u = 72
    eu, su = en_pts[idx_u], sn_pts[idx_u]
    e_pl = eu - su / E_vis
    pb.plot([eu, e_pl], [su, 0], color="green", lw=2.4, dash=[6, 4])
    pb.plot([eu, eu], [0, su], color="muted", lw=1.2, dash=[3, 3])
    pb.dot(eu, su, r=4.5, fill="green")
    pb.dot(e_pl, 0, r=4.5, fill="green")

    # Flèches eps_pl et eps_el sous la décharge
    pb.arrow(0.0, 55, e_pl, 55, color="green", lw=1.8, head_len=8, head_w=3.5)
    pb.text(e_pl / 2, 72, "<b><i>ε</i><sub>pl</sub></b>", size=11, color="green", align="center", bg_box="bg", pad=2)
    pb.arrow(e_pl, 55, eu, 55, color="cyan", lw=1.8, head_len=7, head_w=3.2)
    pb.text((e_pl + eu) / 2 + 0.012, 78, "<b><i>ε</i><sub>el</sub></b>", size=11, color="cyan", align="center", bg_box="bg", pad=2)

    # Courbes principales
    pb.plot(ev_pts, sv_pts, color="red", lw=2.6, dash=[7, 4])
    pb.plot(en_pts, sn_pts, color="blue", lw=3.2)

    # Points clés : sigma_e, R_m (striction), rupture
    pb.dot(eps_y, sig_y, r=5.0, fill="amber")
    pb.text(eps_y + 0.025, sig_y - 38, "<b><i>σ</i><sub>e</sub> (<i>σ</i><sub>0.2</sub>)</b>", size=11.5, color="amber", bg_box="bg", pad=2)
    pb.text(0.010, 155, "Pente <b><i>E</i></b>", size=11, color="blue", bg_box="bg", pad=2)

    pb.dot(0.246, 520.0, r=5.5, fill="blue")
    pb.vline(0.246, color="blue", lw=1.2, dash=[4, 4], alpha=0.6)
    pb.text(0.246, 575, "<b><i>R</i><sub>m</sub> (Début striction : <i>ε</i><sub>v</sub> = <i>n</i>)</b>", size=11, color="blue", align="center", bg_box="bg", pad=2)

    # Rupture (croix)
    pb.dot(en_pts[-1], sn_pts[-1], r=5.5, fill="text")
    pb.text(en_pts[-1], sn_pts[-1] - 32, "<b>Rupture (<i>ε</i><sub>r</sub>)</b>", size=11, color="text", align="center", bg_box="bg", pad=2)
    pb.text(0.16, 705, "<b><i>σ</i><sub>v</sub> = <i>F</i> / <i>A</i></b>\n(continue de monter)", size=11, color="red", align="center", bg_box="bg", pad=2)

    draw_legend(
        ctx,
        460,
        465,
        [
            ("Courbe nominale <i>σ</i><sub>n</sub> = <i>F</i>/<i>A</i><sub>0</sub>", "blue", "line"),
            ("Courbe vraie <i>σ</i><sub>v</sub> = <i>σ</i><sub>n</sub>(1+<i>ε</i><sub>n</sub>)", "red", "dash"),
            ("Décharge élastique (pente <i>E</i>)", "green", "dash"),
        ],
        font_size=10.5,
    )

    # --- Panneau droit : Comparaison des 4 classes ---
    draw_panel_frame(ctx, 858, 92, 598, 544, title="Allures typiques par classe de matériaux (schématique)")
    pb2 = PlotBox(ctx, 922, 148, 502, 425, 0.0, 1.0, 0.0, 1.0)
    pb2.draw_axes(
        xticks=[0.0, 0.5, 1.0],
        xticklabels=["0", "Déf. modérée", "Grande déf."],
        yticks=[0.0, 0.5, 1.0],
        yticklabels=["0", "", "Élevée"],
        xlabel="Déformation <i>ε</i> (échelle non linéaire)",
        ylabel="Contrainte <i>σ</i>",
    )

    # 1. Céramique : pente très raide, rupture fragile brutale
    pb2.plot([0.0, 0.08], [0.0, 0.90], color="red", lw=3.0)
    pb2.dot(0.08, 0.90, r=5.0, fill="red")
    pb2.text(0.10, 0.90, "<b>Céramique / Verre</b>\n(très rigide, fragile)", size=11, color="red", bg_box="bg", pad=2)

    # 2. Métal ductile
    m_x = [0.0, 0.07, 0.14, 0.28, 0.42, 0.52]
    m_y = [0.0, 0.42, 0.50, 0.62, 0.60, 0.52]
    pb2.plot(m_x, m_y, color="blue", lw=3.0)
    pb2.dot(0.52, 0.52, r=5.0, fill="blue")
    pb2.text(0.42, 0.72, "<b>Métal ductile</b>\n(écrouissage + striction)", size=11, color="blue", align="center", bg_box="bg", pad=2)

    # 3. Polymère thermoplastique (étirage à froid avec plateau + durcissement final)
    p_x = [0.0, 0.10, 0.16, 0.24, 0.55, 0.72, 0.80]
    p_y = [0.0, 0.26, 0.29, 0.22, 0.24, 0.34, 0.40]
    pb2.plot(p_x, p_y, color="green", lw=3.0)
    pb2.dot(0.80, 0.40, r=5.0, fill="green")
    pb2.text(0.76, 0.52, "<b>Thermoplastique</b>\n(étirage à froid)", size=11, color="green", align="center", bg_box="bg", pad=2)

    # 4. Élastomère (courbe en S très souple, grande déformation réversible)
    el_x = [i * 0.94 / 80 for i in range(81)]
    el_y = [0.03 + 0.07 * x + 0.14 * (x**4) for x in el_x]
    el_y[0] = 0.0
    pb2.plot(el_x, el_y, color="purple", lw=3.0)
    pb2.text(0.68, 0.22, "<b>Élastomère (<i>T</i> &gt; <i>T</i><sub>g</sub>)</b>\n(élasticité entropique, <i>E</i> ∝ <i>T</i>)", size=10.5, color="purple", align="center", bg_box="bg", pad=2)

    surf.write_to_png(os.path.join(OUT, "mse101_courbe_traction_ecrouissage.png"))


def fig12_rupture_fatigue_paris():
    W, H = 1480, 660
    surf, ctx = new_canvas(
        W,
        H,
        title="MSE-101 : Fatigue (Courbe de Wöhler S–N) & Propagation de fissure (Loi de Paris)",
        subtitle="Gauche : Acier ferritique (limite d'endurance <i>σ</i><sub>D</sub>) vs Aluminium (sans asymptote)  |  Droite : les 3 stades de d<i>a</i>/d<i>N</i>",
    )

    # --- Panneau gauche : Courbe de Wöhler (sigma_a vs log10(N_f)) ---
    draw_panel_frame(ctx, 24, 92, 704, 544, title="Courbe de Wöhler (S–N) : Amplitude <i>σ</i><sub>a</sub> vs Cycles à rupture <i>N</i><sub>f</sub>")
    pb = PlotBox(ctx, 102, 148, 594, 425, 2.0, 9.0, 0.0, 720)
    pb.draw_axes(
        xticks=[2, 3, 4, 5, 6, 7, 8, 9],
        xticklabels=["10²", "10³", "10⁴", "10⁵", "10⁶", "10⁷", "10⁸", "10⁹"],
        yticks=[0, 150, 300, 450, 600],
        xlabel="Nombre de cycles à rupture <i>N</i><sub>f</sub> (échelle logarithmique)",
        ylabel="Amplitude de contrainte <i>σ</i><sub>a</sub> [MPa]",
    )

    # Séparation LCF / HCF vers 10^4 cycles
    pb.vline(4.0, color="muted", lw=1.3, dash=[5, 4])
    pb.text(3.0, 685, "<b>LCF</b> (oligocyclique)\nCoffin-Manson", size=10.5, color="muted", align="center", bg_box="bg", pad=2)
    pb.text(6.5, 685, "<b>HCF</b> (grand nb de cycles — Basquin)", size=10.5, color="muted", align="center", bg_box="bg", pad=2)

    # Acier ferritique (CC) : descend jusqu'à 10^6.5 puis plateau σ_D = 310 MPa !
    pb.plot([2.0, 3.0, 4.0, 6.5, 9.0], [630, 585, 510, 310, 310], color="blue", lw=3.2)
    pb.hline(310, color="blue", lw=1.3, dash=[5, 4], alpha=0.6)
    pb.dot(6.5, 310, r=5.0, fill="blue")
    pb.text(7.75, 405, "<b>Limite d'endurance <i>σ</i><sub>D</sub></b>\n(vie infinie si <i>σ</i><sub>a</sub> &lt; <i>σ</i><sub>D</sub>)", size=10.5, color="blue", align="center", bg_box="bg", pad=3)

    # Alliage d'Aluminium (CFC) : descend continuellement sans asymptote !
    pb.plot([2.0, 3.0, 4.0, 6.0, 8.0, 9.0], [450, 405, 345, 225, 135, 100], color="red", lw=3.2)
    pb.text(7.8, 250, "<b>Alliage Al (CFC)</b>\nPas de limite <i>σ</i><sub>D</sub> !", size=10.5, color="red", align="center", bg_box="bg", pad=3)

    draw_legend(
        ctx,
        118,
        472,
        [
            ("Acier ferritique CC (asymptote <i>σ</i><sub>D</sub> ≈ 0.4–0.5 <i>R</i><sub>m</sub>)", "blue", "line"),
            ("Alliage d'aluminium CFC (courbe décroissante)", "red", "line"),
        ],
        font_size=10.5,
    )

    # --- Panneau droit : Loi de Paris log(da/dN) vs log(Delta K) ---
    draw_panel_frame(ctx, 752, 92, 704, 544, title="Propagation de fissure (Log–Log) : Loi de Paris da/dN = A (ΔK)ᵐ")
    pb2 = PlotBox(ctx, 834, 148, 590, 425, 0.3, 2.1, -10.5, -3.5)
    pb2.draw_axes(
        xticks=[0.5, 1.0, 1.5, 2.0],
        xticklabels=["3", "10", "30", "100"],
        yticks=[-10, -8, -6, -4],
        yticklabels=["10⁻¹⁰", "10⁻⁸", "10⁻⁶", "10⁻⁴"],
        xlabel="Étendue Δ<i>K</i> [MPa·m<sup>1/2</sup>] (échelle log)",
        ylabel="Vitesse d<i>a</i>/d<i>N</i> [m/cycle] (échelle log)",
    )

    # Zones des 3 stades (bandes colorées très légères)
    def shade_x(x1, x2, col):
        pb2.clip_start()
        set_color(ctx, col, 0.06)
        ctx.rectangle(pb2.px(x1), pb2.y, pb2.px(x2) - pb2.px(x1), pb2.h)
        ctx.fill()
        pb2.clip_end()

    shade_x(0.3, 0.72, "green")
    shade_x(0.72, 1.68, "blue")
    shade_x(1.68, 2.1, "red")

    # Asymptotes Delta K_th (log10 ~ 0.62 -> ~4.2 MPa sqrt(m)) et K_Ic (log10 ~ 1.85 -> ~70 MPa sqrt(m))
    pb2.vline(0.62, color="green", lw=1.6, dash=[5, 4])
    pb2.vline(1.85, color="red", lw=1.6, dash=[5, 4])

    # Courbe sigmoïde en log-log : asymptote verticale en 0.62, droite de pente m=3.2 au milieu, asymptote verticale en 1.85
    xs_p, ys_p = [], []
    for i in range(280):
        lx = 0.635 + (1.835 - 0.635) * i / 279.0
        # Linéaire de pente 3.2 centré en lx=1.2 -> y = -7.3 + 3.2*(lx - 1.2)
        y_lin = -7.3 + 3.2 * (lx - 1.2)
        # Chute au seuil et divergence en K_Ic
        y_val = y_lin - 0.14 / (lx - 0.62) + 0.14 / (1.85 - lx)
        if -10.5 <= y_val <= -3.5:
            xs_p.append(lx)
            ys_p.append(y_val)
    pb2.plot(xs_p, ys_p, color="purple", lw=3.2)

    # Triangle de pente m sur le stade II (Paris)
    x_a, x_b = 1.02, 1.38
    y_a = -7.3 + 3.2 * (x_a - 1.2)
    y_b = -7.3 + 3.2 * (x_b - 1.2)
    pb2.plot([x_a, x_b, x_b], [y_a, y_a, y_b], color="blue", lw=2.0, dash=[4, 3])
    pb2.text(x_b + 0.05, (y_a + y_b) / 2, "<b>Pente = <i>m</i></b>\n(≈ 2–4 métaux)", size=11, color="blue", valign="center", bg_box="bg", pad=2)

    # Labels des 3 stades & seuils
    pb2.text(0.51, -4.1, "<b>Stade I</b>\nSeuil", size=10.5, color="green", align="center", bg_box="bg", pad=2)
    pb2.text(1.20, -4.1, "<b>Stade II : Loi de Paris</b>\nd<i>a</i>/d<i>N</i> = <i>A</i> (Δ<i>K</i>)<sup><i>m</i></sup>", size=11, color="blue", align="center", bg_box="bg", pad=3)
    pb2.text(1.94, -4.1, "<b>Stade III</b>\nRupture", size=10.5, color="red", align="center", bg_box="bg", pad=2)
    pb2.text(0.60, -9.9, "<b>Δ<i>K</i><sub>th</sub></b>", dx=-6, size=11, color="green", align="right", bg_box="bg", pad=2)
    pb2.text(1.87, -9.9, "<b><i>K</i><sub>Ic</sub></b>", dx=6, size=11, color="red", align="left", bg_box="bg", pad=2)

    surf.write_to_png(os.path.join(OUT, "mse101_rupture_fatigue_paris.png"))


def run_all():
    fig9_potentiel_interatomique()
    fig10_structures_cristallines()
    fig11_courbe_traction_ecrouissage()
    fig12_rupture_fatigue_paris()
    print("MSE-101: 4 figures générées.")


if __name__ == "__main__":
    run_all()
