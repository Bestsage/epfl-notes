"""
plot_kit.py — Moteur graphique scientifique (PyCairo + PangoCairo)
Génère des figures haute résolution prêtes pour Obsidian sans dépendance externe.
"""
import math
import re
import cairo
import gi

gi.require_version("Pango", "1.0")
gi.require_version("PangoCairo", "1.0")
from gi.repository import Pango, PangoCairo

# Palette scientifique lisible (compatible Daltonisme, fond clair)
COLORS = {
    "bg": (1.0, 1.0, 1.0),
    "panel_bg": (0.985, 0.990, 0.996),
    "border": (0.80, 0.84, 0.89),
    "grid": (0.89, 0.92, 0.95),
    "axis": (0.18, 0.24, 0.32),
    "text": (0.06, 0.09, 0.16),
    "muted": (0.39, 0.45, 0.55),
    "blue": (0.145, 0.388, 0.922),      # #2563EB
    "red": (0.863, 0.149, 0.149),       # #DC2626
    "green": (0.020, 0.588, 0.412),     # #059669
    "amber": (0.851, 0.467, 0.024),     # #D97706
    "purple": (0.486, 0.227, 0.929),    # #7C3AED
    "cyan": (0.031, 0.569, 0.698),      # #0891B2
    "slate": (0.278, 0.333, 0.412),     # #475569
    "pink": (0.859, 0.153, 0.467),      # #DB2777
}


def set_color(ctx, col, alpha=1.0):
    if isinstance(col, str):
        col = COLORS[col]
    ctx.set_source_rgba(col[0], col[1], col[2], alpha)


def new_canvas(width, height, title=None, subtitle=None):
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, width, height)
    ctx = cairo.Context(surface)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    # Fond blanc pur + bordure légère
    set_color(ctx, "bg")
    ctx.rectangle(0, 0, width, height)
    ctx.fill()
    set_color(ctx, "border")
    ctx.set_line_width(2.0)
    ctx.rectangle(1, 1, width - 2, height - 2)
    ctx.stroke()

    if title:
        draw_text(
            ctx,
            width / 2,
            24,
            f"<b>{title}</b>",
            size=19,
            color="text",
            align="center",
            valign="top",
        )
    if subtitle:
        draw_text(
            ctx,
            width / 2,
            54,
            subtitle,
            size=12.5,
            color="muted",
            align="center",
            valign="top",
        )
    return surface, ctx


def draw_text(
    ctx,
    x,
    y,
    markup,
    size=13,
    font="Noto Sans",
    color="text",
    alpha=1.0,
    align="left",
    valign="top",
    angle=0.0,
    bg_box=None,
    pad=4,
):
    layout = PangoCairo.create_layout(ctx)
    desc = Pango.FontDescription(f"{font} {size}")
    layout.set_font_description(desc)
    safe_markup = re.sub(r"&(?!(?:lt|gt|amp|quot|apos|#\d+|#x[0-9a-fA-F]+);)", "&amp;", markup)
    layout.set_markup(safe_markup)
    if align == "center":
        layout.set_alignment(Pango.Alignment.CENTER)
    elif align == "right":
        layout.set_alignment(Pango.Alignment.RIGHT)
    else:
        layout.set_alignment(Pango.Alignment.LEFT)

    w, h = layout.get_pixel_size()
    ox = 0.0 if align == "left" else (-w / 2.0 if align == "center" else -w)
    oy = 0.0 if valign == "top" else (-h / 2.0 if valign == "center" else -h)

    ctx.save()
    ctx.translate(x, y)
    if angle != 0.0:
        ctx.rotate(angle)
    if bg_box is not None:
        set_color(ctx, bg_box, 0.92)
        rounded_rect(ctx, ox - pad, oy - pad / 2, w + 2 * pad, h + pad, 4)
        ctx.fill()
    ctx.move_to(ox, oy)
    set_color(ctx, color, alpha)
    PangoCairo.show_layout(ctx, layout)
    ctx.new_path()
    ctx.restore()
    return w, h


def rounded_rect(ctx, x, y, w, h, r=8):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def draw_panel_frame(ctx, x, y, w, h, title=None):
    set_color(ctx, "panel_bg")
    rounded_rect(ctx, x, y, w, h, 10)
    ctx.fill()
    set_color(ctx, "border")
    ctx.set_line_width(1.3)
    rounded_rect(ctx, x, y, w, h, 10)
    ctx.stroke()
    if title:
        draw_text(
            ctx,
            x + w / 2,
            y + 12,
            f"<b>{title}</b>",
            size=14,
            color="text",
            align="center",
            valign="top",
        )


def draw_arrow(ctx, x1, y1, x2, y2, color="axis", lw=2.2, head_len=11, head_w=4.5, alpha=1.0, dash=None):
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    if L < 1e-6:
        return
    ux, uy = dx / L, dy / L
    px, py = -uy, ux

    ctx.save()
    ctx.new_path()
    set_color(ctx, color, alpha)
    ctx.set_line_width(lw)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if dash:
        ctx.set_dash(dash)
    ctx.move_to(x1, y1)
    ctx.line_to(x2 - ux * head_len * 0.78, y2 - uy * head_len * 0.78)
    ctx.stroke()

    ctx.set_dash([])
    ctx.move_to(x2, y2)
    ctx.line_to(x2 - ux * head_len + px * head_w, y2 - uy * head_len + py * head_w)
    ctx.line_to(x2 - ux * head_len - px * head_w, y2 - uy * head_len - py * head_w)
    ctx.close_path()
    ctx.fill()
    ctx.restore()


def draw_dot(ctx, x, y, r=4.5, fill="blue", stroke="bg", sw=1.5, alpha=1.0):
    ctx.save()
    ctx.new_path()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    set_color(ctx, fill, alpha)
    ctx.fill_preserve()
    if stroke and sw > 0:
        set_color(ctx, stroke, alpha)
        ctx.set_line_width(sw)
        ctx.stroke()
    else:
        ctx.new_path()
    ctx.restore()


def draw_sphere(ctx, x, y, r, base_rgb, border_alpha=0.35):
    """Dessine une sphère 3D ombrée avec reflet radial."""
    ctx.save()
    ctx.new_path()
    hi = tuple(min(1.0, c + 0.55) for c in base_rgb)
    lo = tuple(max(0.0, c * 0.45) for c in base_rgb)
    pat = cairo.RadialGradient(x - r * 0.32, y - r * 0.34, r * 0.08, x, y, r)
    pat.add_color_stop_rgb(0.0, *hi)
    pat.add_color_stop_rgb(0.55, *base_rgb)
    pat.add_color_stop_rgb(1.0, *lo)
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.set_source(pat)
    ctx.fill_preserve()
    ctx.set_source_rgba(lo[0], lo[1], lo[2], border_alpha)
    ctx.set_line_width(1.1)
    ctx.stroke()
    ctx.restore()


def draw_right_angle(ctx, vx, vy, ax, ay, bx, by, size=12, color="muted", lw=1.4):
    """Carré d'angle droit au sommet (vx,vy) vers directions (ax,ay) et (bx,by)."""
    la = math.hypot(ax, ay)
    lb = math.hypot(bx, by)
    if la < 1e-6 or lb < 1e-6:
        return
    uax, uay = ax / la * size, ay / la * size
    ubx, uby = bx / lb * size, by / lb * size
    ctx.save()
    set_color(ctx, color)
    ctx.set_line_width(lw)
    ctx.move_to(vx + uax, vy + uay)
    ctx.line_to(vx + uax + ubx, vy + uay + uby)
    ctx.line_to(vx + ubx, vy + uby)
    ctx.stroke()
    ctx.restore()


def draw_legend(ctx, x, y, items, width=None, font_size=11.5):
    """items: liste de tuples (label, color, style) où style in ('line','dash','dot')."""
    line_h = 22
    pad_x, pad_y = 12, 8
    if width is None:
        max_w = 0
        for label, _, _ in items:
            layout = PangoCairo.create_layout(ctx)
            layout.set_font_description(Pango.FontDescription(f"Noto Sans {font_size}"))
            layout.set_markup(label)
            tw, _ = layout.get_pixel_size()
            max_w = max(max_w, tw)
        width = max_w + 54
    h = len(items) * line_h + 2 * pad_y

    ctx.save()
    set_color(ctx, "bg", 0.95)
    rounded_rect(ctx, x, y, width, h, 7)
    ctx.fill_preserve()
    set_color(ctx, "border")
    ctx.set_line_width(1.2)
    ctx.stroke()

    for idx, (label, col, style) in enumerate(items):
        cy = y + pad_y + idx * line_h + line_h / 2
        if style == "dot":
            draw_dot(ctx, x + pad_x + 12, cy, r=4.5, fill=col, stroke="bg", sw=1.2)
        else:
            ctx.save()
            set_color(ctx, col)
            ctx.set_line_width(2.6)
            if style == "dash":
                ctx.set_dash([6, 4])
            ctx.move_to(x + pad_x, cy)
            ctx.line_to(x + pad_x + 24, cy)
            ctx.stroke()
            ctx.restore()
        draw_text(ctx, x + pad_x + 32, cy, label, size=font_size, color="text", valign="center")
    ctx.restore()


class PlotBox:
    """Système d'axes cartésiens 2D avec grille, graduations et clipping."""

    def __init__(self, ctx, x, y, w, h, xmin, xmax, ymin, ymax):
        self.ctx = ctx
        self.x, self.y, self.w, self.h = x, y, w, h
        self.xmin, self.xmax = xmin, xmax
        self.ymin, self.ymax = ymin, ymax

    def px(self, vx):
        return self.x + (vx - self.xmin) / (self.xmax - self.xmin) * self.w

    def py(self, vy):
        return self.y + self.h - (vy - self.ymin) / (self.ymax - self.ymin) * self.h

    def draw_axes(
        self,
        xticks=None,
        yticks=None,
        xlabel=None,
        ylabel=None,
        xticklabels=None,
        yticklabels=None,
        centered_axes=False,
        grid=True,
        box_frame=True,
    ):
        ctx = self.ctx
        ctx.save()
        # Fond zone graphe
        set_color(ctx, "bg")
        ctx.rectangle(self.x, self.y, self.w, self.h)
        ctx.fill()

        if grid:
            set_color(ctx, "grid")
            ctx.set_line_width(1.0)
            if xticks:
                for t in xticks:
                    tx = self.px(t)
                    ctx.move_to(tx, self.y)
                    ctx.line_to(tx, self.y + self.h)
                ctx.stroke()
            if yticks:
                for t in yticks:
                    ty = self.py(t)
                    ctx.move_to(self.x, ty)
                    ctx.line_to(self.x + self.w, ty)
                ctx.stroke()

        if box_frame and not centered_axes:
            set_color(ctx, "axis")
            ctx.set_line_width(1.4)
            ctx.rectangle(self.x, self.y, self.w, self.h)
            ctx.stroke()

        if centered_axes:
            if self.ymin <= 0 <= self.ymax:
                y0 = self.py(0)
                draw_arrow(ctx, self.x, y0, self.x + self.w + 8, y0, color="axis", lw=1.6, head_len=9, head_w=3.8)
            if self.xmin <= 0 <= self.xmax:
                x0 = self.px(0)
                draw_arrow(ctx, x0, self.y + self.h, x0, self.y - 8, color="axis", lw=1.6, head_len=9, head_w=3.8)
            if box_frame:
                set_color(ctx, "border")
                ctx.set_line_width(1.0)
                ctx.rectangle(self.x, self.y, self.w, self.h)
                ctx.stroke()

        # Ticks X
        if xticks:
            for i, t in enumerate(xticks):
                tx = self.px(t)
                ty_base = self.y + self.h
                set_color(ctx, "axis")
                ctx.set_line_width(1.2)
                ctx.move_to(tx, ty_base)
                ctx.line_to(tx, ty_base + 5)
                ctx.stroke()
                lbl = xticklabels[i] if xticklabels else (f"{t:g}")
                draw_text(ctx, tx, ty_base + 8, lbl, size=10.5, color="muted", align="center", valign="top")

        # Ticks Y
        if yticks:
            for i, t in enumerate(yticks):
                ty = self.py(t)
                tx_base = self.x
                set_color(ctx, "axis")
                ctx.set_line_width(1.2)
                ctx.move_to(tx_base - 5, ty)
                ctx.line_to(tx_base, ty)
                ctx.stroke()
                lbl = yticklabels[i] if yticklabels else (f"{t:g}")
                draw_text(ctx, tx_base - 9, ty, lbl, size=10.5, color="muted", align="right", valign="center")

        if xlabel:
            draw_text(ctx, self.x + self.w / 2, self.y + self.h + 27, xlabel, size=12, color="text", align="center")
        if ylabel:
            draw_text(
                ctx,
                self.x - 56,
                self.y + self.h / 2,
                ylabel,
                size=12,
                color="text",
                align="center",
                valign="center",
                angle=-math.pi / 2,
            )
        ctx.restore()

    def clip_start(self):
        self.ctx.save()
        self.ctx.rectangle(self.x, self.y, self.w, self.h)
        self.ctx.clip()

    def clip_end(self):
        self.ctx.restore()

    def plot(self, xs, ys, color="blue", lw=2.5, dash=None, alpha=1.0, clip=True):
        if len(xs) < 2:
            return
        ctx = self.ctx
        if clip:
            self.clip_start()
        else:
            ctx.save()
        set_color(ctx, color, alpha)
        ctx.set_line_width(lw)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        if dash:
            ctx.set_dash(dash)
        started = False
        for xv, yv in zip(xs, ys):
            if xv is None or yv is None or math.isnan(xv) or math.isnan(yv) or math.isinf(yv):
                started = False
                continue
            p_x, p_y = self.px(xv), self.py(yv)
            if not started:
                ctx.move_to(p_x, p_y)
                started = True
            else:
                ctx.line_to(p_x, p_y)
        ctx.stroke()
        ctx.restore()

    def vline(self, xv, color="muted", lw=1.3, dash=None, alpha=0.8):
        self.plot([xv, xv], [self.ymin, self.ymax], color=color, lw=lw, dash=dash, alpha=alpha)

    def hline(self, yv, color="muted", lw=1.3, dash=None, alpha=0.8):
        self.plot([self.xmin, self.xmax], [yv, yv], color=color, lw=lw, dash=dash, alpha=alpha)

    def arrow(self, x1, y1, x2, y2, **kwargs):
        draw_arrow(self.ctx, self.px(x1), self.py(y1), self.px(x2), self.py(y2), **kwargs)

    def dot(self, xv, yv, **kwargs):
        draw_dot(self.ctx, self.px(xv), self.py(yv), **kwargs)

    def text(self, xv, yv, markup, dx=0, dy=0, **kwargs):
        draw_text(self.ctx, self.px(xv) + dx, self.py(yv) + dy, markup, **kwargs)
