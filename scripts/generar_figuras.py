"""Genera las 44 figuras editoriales OMMNL 2026 (22 Modo Dia + 22 Modo Noche).

- *_prob.png: Modo Dia (fondo transparente optimizado para crema #FAF4EA / blanco #FFFFFF).
- *_sol.png : Modo Noche (fondo transparente con trazos crema #FAF4EA, dorado #F2C265
              y menta #5EE0B8, optimizado para tarjetas azul marino #162D59 / #1F3B70).
"""
import os
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyBboxPatch, Wedge

OUT = os.path.join("canva_lote", "figuras")
os.makedirs(OUT, exist_ok=True)

THEMES = {
    "prob": {
        "ink": "#162D59",          # Azul Marino OMMNL (contornos y texto principal)
        "muted": "#526480",        # Texto secundario
        "surface": "#FFFFFF",      # Relleno limpio base
        "surface_alt": "#F3ECE0",  # Relleno crema sutil
        "chip_bg": "#FAF4EA",      # Fondo cajita de etiquetas sobre flechas
        "primary": "#162D59",      # Azul OMMNL
        "steel": "#4A7C9B",        # Azul acero legible en dia
        "steel_lt": "#DCEAF2",     # Relleno celeste suave
        "gold": "#B3883B",         # Ocre escudo legible en dia
        "gold_bright": "#F2C265",  # Dorado espiral
        "gold_lt": "#FBF0D9",      # Relleno dorado suave
        "coral": "#C85A4B",        # Terracota OMM
        "coral_lt": "#FBE7E4",     # Relleno terracota suave
        "accent": "#1E7E66",       # Esmeralda OMM
        "accent_lt": "#DAF0E9",    # Relleno esmeralda suave
        "ink_on_fill": "#FFFFFF",  # Texto sobre bloques oscuros/color
        "ink_on_gold": "#162D59",  # Texto sobre dorado brillante
        "ink_blot": "#162D59",     # Mancha de tinta
    },
    "sol": {
        "ink": "#FAF4EA",          # Crema claro OMMNL (contornos y texto principal en noche)
        "muted": "#B8C9DF",        # Texto secundario noche
        "surface": "#1F3B70",      # Azul tarjeta nocturna
        "surface_alt": "#2A4B87",  # Azul elevado noche
        "chip_bg": "#162D59",      # Fondo cajita etiquetas noche
        "primary": "#8EC5DF",      # Celeste luminoso (destacado azul noche)
        "steel": "#8EC5DF",        # Azul acero luminoso
        "steel_lt": "#274B7A",     # Relleno azul acero oscuro
        "gold": "#F2C265",         # Dorado espiral luminoso
        "gold_bright": "#F2C265",  # Dorado brillante
        "gold_lt": "#4B4437",      # Relleno dorado suave sobre noche
        "coral": "#F28C7D",        # Terracota suave noche
        "coral_lt": "#5A3343",     # Relleno coral oscuro
        "accent": "#5EE0B8",       # Menta luminosa (solucion / exito noche)
        "accent_lt": "#1B4E56",    # Relleno menta oscuro
        "ink_on_fill": "#162D59",  # Texto oscuro sobre menta/dorado
        "ink_on_gold": "#162D59",  # Texto oscuro sobre dorado
        "ink_blot": "#0F2042",     # Mancha de tinta
    },
}

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["font.weight"] = "bold"


def new_fig(w=6.0, h=3.75):
    fig, ax = plt.subplots(figsize=(w, h), dpi=200)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("none")
    ax.axis("off")
    ax.set_aspect("equal")
    return fig, ax


def save_fig(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=200, transparent=True, bbox_inches="tight", pad_inches=0.14)
    plt.close(fig)


def dim_arrow(ax, p1, p2, text, T, offset=(0, 0), color=None, fontsize=11.5):
    col = color or T["ink"]
    ax.annotate(
        "", xy=p2, xytext=p1,
        arrowprops=dict(arrowstyle="<->", color=col, lw=2.0, shrinkA=0, shrinkB=0)
    )
    mx = (p1[0] + p2[0]) / 2 + offset[0]
    my = (p1[1] + p2[1]) / 2 + offset[1]
    ax.text(mx, my, text, color=col, ha="center", va="center", fontsize=fontsize,
            bbox=dict(boxstyle="round,pad=0.2", fc=T["chip_bg"], ec="none", alpha=0.9))


# =====================================================================
# 1. D01 RETO: 9 rectangulos iguales (Escolar 2018 #8)
# =====================================================================
def draw_d01_reto():
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(6.0, 4.0)
        rects = [
            (0, 0, 10, 4), (10, 0, 10, 4),
            (0, 4, 4, 10), (4, 4, 4, 10), (8, 4, 4, 10), (12, 4, 4, 10), (16, 4, 4, 10),
            (0, 14, 10, 4), (10, 14, 10, 4),
        ]
        for idx, (x, y, w, h) in enumerate(rects):
            if mode == "prob":
                fc = T["steel_lt"] if idx in (0, 1, 7, 8) else T["surface"]
            else:
                fc = T["steel_lt"] if idx in (0, 1, 7, 8) else T["gold_lt"]
            ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=T["ink"], lw=2.2))

        if mode == "prob":
            dim_arrow(ax, (0, 19.3), (10, 19.3), "10 cm", T, offset=(0, 0.95), color=T["gold"], fontsize=12)
            ax.set_xlim(-2, 22)
            ax.set_ylim(-1.5, 22)
        else:
            dim_arrow(ax, (0, 19.4), (20, 19.4), "10 + 10 = 20 cm", T, offset=(0, 1.1), color=T["steel"], fontsize=11)
            for k in range(5):
                ax.text(2 + 4 * k, 9, "4", ha="center", va="center", color=T["gold"], fontsize=12.5)
            ax.text(5, 16, "10", ha="center", va="center", color=T["ink"], fontsize=11.5)
            ax.text(15, 16, "10", ha="center", va="center", color=T["ink"], fontsize=11.5)
            dim_arrow(ax, (21.3, 0), (21.3, 18), "4+10+4\n= 18 cm", T, offset=(2.9, 0), color=T["accent"], fontsize=10.5)
            ax.set_xlim(-1.5, 26.8)
            ax.set_ylim(-1.5, 22.6)
        save_fig(fig, f"d01_reto_{mode}.png")


# =====================================================================
# 2. D03 FACIL: Los dardos de Diana (Escolar 2018 #3)
# =====================================================================
def draw_d03_facil():
    def draw_dart(ax, tip_x, tip_y, angle_deg, col):
        rad = math.radians(angle_deg)
        tail_x = tip_x + 1.05 * math.cos(rad)
        tail_y = tip_y + 1.05 * math.sin(rad)
        ax.annotate(
            "", xy=(tip_x, tip_y), xytext=(tail_x, tail_y),
            arrowprops=dict(arrowstyle="-|>,head_width=0.35,head_length=0.55",
                            color=col, lw=2.6, shrinkA=0, shrinkB=0)
        )

    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(6.6, 3.4)
        centers = [0.0, 3.6, 7.2]
        titles = ["1ª ronda", "2ª ronda", "3ª ronda"]
        scores = ["6 pts", "8 pts", "? pts"] if mode == "prob" else ["2+2+2 = 6", "2+2+4 = 8", "4+4+4 = 12"]
        darts_cfg = [
            [(-0.78, 0.35, 115), (0.12, 0.85, 85), (0.82, 0.25, 60)],
            [(-0.75, 0.32, 115), (0.78, 0.30, 65), (0.05, 0.08, 82)],
            [(-0.22, -0.05, 115), (0.02, 0.10, 88), (0.24, -0.04, 62)],
        ]
        for cx, title, score, darts in zip(centers, titles, scores, darts_cfg):
            ax.add_patch(Circle((cx, 0), 1.25, fc=T["steel_lt"], ec=T["ink"], lw=2.2))
            ax.add_patch(Circle((cx, 0), 0.58, fc=T["gold_lt"], ec=T["ink"], lw=2.0))
            if mode == "sol":
                ax.text(cx, -0.92, "+2", ha="center", va="center", color=T["steel"], fontsize=10.5)
                ax.text(cx, -0.25, "+4", ha="center", va="center", color=T["gold"], fontsize=10.5)
            for dx, dy, ang in darts:
                draw_dart(ax, cx + dx, dy, ang, T["coral"])
            ax.text(cx, -1.72, title, ha="center", va="center", color=T["muted"], fontsize=10.5)
            sc_col = T["accent"] if (mode == "sol" and "12" in score) else (T["coral"] if "?" in score else T["ink"])
            box_fc = T["accent_lt"] if (mode == "sol" and "12" in score) else (T["gold_lt"] if "?" in score else T["surface_alt"])
            ax.text(cx, -2.28, score, ha="center", va="center", color=sc_col, fontsize=11.5,
                    bbox=dict(boxstyle="round,pad=0.28", fc=box_fc, ec=sc_col, lw=1.5))
        ax.set_xlim(-1.7, 8.9)
        ax.set_ylim(-2.85, 2.2)
        save_fig(fig, f"d03_facil_{mode}.png")


# =====================================================================
# 3. D03 RETO: Multiplicacion con estrellas (Escolar 2018 #10)
# =====================================================================
def draw_d03_reto():
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(6.2, 2.5)
        tokens = (
            [("★", True), ("3", False), ("×", None), ("2", False), ("★", True), ("=", None), ("3", False), ("★", True), ("2", False)]
            if mode == "prob" else
            [("1", True), ("3", False), ("×", None), ("2", False), ("4", True), ("=", None), ("3", False), ("1", True), ("2", False)]
        )
        x = 0.0
        for ch, is_star in tokens:
            if is_star is None:
                ax.text(x + 0.35, 0.6, ch, ha="center", va="center", color=T["ink"], fontsize=28)
                x += 0.85
            else:
                if is_star:
                    fc = T["gold_bright"] if mode == "prob" else T["accent"]
                    ec = T["gold"] if mode == "prob" else T["accent"]
                    tc = T["ink_on_gold"]
                else:
                    fc = T["surface"]
                    ec = T["ink"]
                    tc = T["ink"]
                box = FancyBboxPatch((x, 0.05), 0.92, 1.1, boxstyle="round,pad=0.06,rounding_size=0.18",
                                     fc=fc, ec=ec, lw=2.3)
                ax.add_patch(box)
                ax.text(x + 0.46, 0.6, ch, ha="center", va="center", color=tc, fontsize=26)
                x += 1.05
        if mode == "sol":
            ax.text(x / 2 - 0.1, -0.58, "Suma de los 3 dígitos tapados:  1 + 4 + 1 = 6",
                    ha="center", va="center", color=T["accent"], fontsize=13)
            ax.set_ylim(-1.05, 1.45)
        else:
            ax.set_ylim(-0.3, 1.45)
        ax.set_xlim(-0.3, x + 0.2)
        save_fig(fig, f"d03_reto_{mode}.png")


# =====================================================================
# 4. D05 RETO: Rectangulo con dos triangulos sombreados (Benjamin 2018 #5)
# =====================================================================
def draw_d05_reto():
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(6.0, 3.6)
        W, H, y_mid = 8.0, 4.8, 3.3
        ax_x, bx_x = 2.0, 5.4
        ax.add_patch(Rectangle((0, 0), W, H, fc=T["surface"], ec=T["ink"], lw=2.6))
        t1 = Polygon([(0, H), (W, H), (ax_x, y_mid)], fc=T["gold_bright"], ec=T["ink"], lw=2.0, alpha=0.90)
        t2 = Polygon([(0, 0), (W, 0), (bx_x, y_mid)], fc=T["steel"], ec=T["ink"], lw=2.0, alpha=0.88)
        ax.add_patch(t1)
        ax.add_patch(t2)
        ax.plot([-0.5, W + 0.5], [y_mid, y_mid], color=T["ink"], lw=2.0)
        ax.plot([ax_x, bx_x], [y_mid, y_mid], "o", color=T["ink"], ms=6.5)
        ax.text(ax_x - (0.35 if mode == "sol" else 0.15), y_mid - 0.42, "A", color=T["ink"], fontsize=13, ha="center")
        ax.text(bx_x + 0.15, y_mid + 0.42, "B", color=T["ink"], fontsize=13, ha="center")
        if mode == "sol":
            ax.plot([ax_x, ax_x], [y_mid, H], "--", color=T["ink"], lw=1.7)
            ax.plot([bx_x, bx_x], [0, y_mid], "--", color=T["ink"], lw=1.7)
            ax.text(0.55, 3.65, "s", color=T["ink"], fontsize=12)
            ax.text(1.45, 4.35, "s", color=T["ink_on_gold"], fontsize=12)
            ax.text(4.3, 4.35, "r", color=T["ink_on_gold"], fontsize=12)
            ax.text(6.6, 3.65, "r", color=T["ink"], fontsize=12)
            ax.text(1.5, 2.2, "t", color=T["ink"], fontsize=13)
            ax.text(3.7, 0.9, "t", color=T["ink_on_gold"], fontsize=13)
            ax.text(6.1, 0.9, "u", color=T["ink_on_gold"], fontsize=13)
            ax.text(7.35, 2.2, "u", color=T["ink"], fontsize=13)
            ax.text(W / 2, -0.68, "Sombreado = Resto = 10 cm²  →  Total = 20 cm²",
                    ha="center", va="center", color=T["accent"], fontsize=12)
            ax.set_ylim(-1.1, H + 0.6)
        else:
            ax.set_ylim(-0.5, H + 0.6)
        ax.set_xlim(-0.8, W + 0.8)
        save_fig(fig, f"d05_reto_{mode}.png")


# =====================================================================
# 5. D06 FACIL: Caminos de Ana, Mari y Juan (Escolar 2018 #5)
# =====================================================================
def draw_d06_facil():
    def draw_house(ax, x, y, label, wall_col, roof_col, T):
        ax.add_patch(Rectangle((x - 0.42, y - 0.35), 0.84, 0.62, fc=wall_col, ec=T["ink"], lw=2.0))
        roof = Polygon([(x - 0.55, y + 0.27), (x + 0.55, y + 0.27), (x, y + 0.72)], fc=roof_col, ec=T["ink"], lw=1.6)
        ax.add_patch(roof)
        ax.text(x, y - 0.72, label, ha="center", va="center", color=T["ink"], fontsize=12.5)

    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(6.2, 3.8)
        p_ana, p_cruce, p_mari, p_juan = (-3.2, 0.1), (0.0, 0.0), (3.2, 1.45), (3.2, -1.4)
        t = np.linspace(0, 1, 80)
        x1 = p_ana[0] + (p_cruce[0] - p_ana[0]) * t
        y1 = p_ana[1] + (p_cruce[1] - p_ana[1]) * t + 0.35 * np.sin(np.pi * t)
        x2 = p_cruce[0] + (p_mari[0] - p_cruce[0]) * t
        y2 = p_cruce[1] + (p_mari[1] - p_cruce[1]) * t + 0.28 * np.sin(np.pi * t)
        x3 = p_cruce[0] + (p_juan[0] - p_cruce[0]) * t
        y3 = p_cruce[1] + (p_juan[1] - p_cruce[1]) * t - 0.28 * np.sin(np.pi * t)

        for (xx, yy, hi) in [(x1, y1, True), (x2, y2, False), (x3, y3, True)]:
            ax.plot(xx, yy, color=T["ink"], lw=9.0, solid_capstyle="round")
            inner = (T["accent"] if hi else T["steel"]) if mode == "sol" else T["surface"]
            ax.plot(xx, yy, color=inner, lw=5.2, solid_capstyle="round")

        ax.plot(*p_cruce, "o", color=T["gold_bright"], mec=T["ink"], mew=2.2, ms=13, zorder=6)
        ax.text(0.0, -0.52, "Cruce", ha="center", va="center", color=T["ink"], fontsize=10)

        roof_c = T["ink"] if mode == "prob" else T["surface_alt"]
        draw_house(ax, *p_ana, "Ana", T["gold_bright"], roof_c, T)
        draw_house(ax, *p_mari, "Mari", T["steel"], roof_c, T)
        draw_house(ax, *p_juan, "Juan", T["coral"], roof_c, T)

        ax.text(1.55, 1.38, "9 km", ha="center", va="center", color=T["steel"], fontsize=12,
                bbox=dict(boxstyle="round,pad=0.24", fc=T["steel_lt"], ec=T["steel"], lw=1.4))
        if mode == "prob":
            ax.text(-1.6, 0.88, "Ana → Mari = 16 km", ha="center", va="center", color=T["ink"], fontsize=10.5,
                    bbox=dict(boxstyle="round,pad=0.22", fc=T["surface_alt"], ec=T["ink"], lw=1.1))
            ax.text(-1.6, -1.35, "Mari → Juan = 20 km", ha="center", va="center", color=T["ink"], fontsize=10.5,
                    bbox=dict(boxstyle="round,pad=0.22", fc=T["surface_alt"], ec=T["ink"], lw=1.1))
        else:
            ax.text(-1.6, 0.92, "16 − 9 = 7 km", ha="center", va="center", color=T["accent"], fontsize=11.5,
                    bbox=dict(boxstyle="round,pad=0.24", fc=T["accent_lt"], ec=T["accent"], lw=1.4))
            ax.text(1.15, -1.78, "20 − 9 = 11 km", ha="center", va="center", color=T["accent"], fontsize=11.5,
                    bbox=dict(boxstyle="round,pad=0.24", fc=T["accent_lt"], ec=T["accent"], lw=1.4))
            ax.text(-1.95, -1.52, "Ana → Juan:\n7 + 11 = 18 km", ha="center", va="center", color=T["ink_on_gold"], fontsize=11.5,
                    bbox=dict(boxstyle="round,pad=0.35", fc=T["accent"], ec=T["ink"], lw=1.6))
        ax.set_xlim(-4.35, 4.35)
        ax.set_ylim(-2.5, 2.5)
        save_fig(fig, f"d06_facil_{mode}.png")


# =====================================================================
# 6. D06 RETO: Cuadricula 3x3 (Benjamin 2018 #7)
# =====================================================================
def draw_d06_reto():
    grid_vals = [[1, 8, 7], [3, 5, 6], [9, 4, 2]]
    row_sums = [16, 14, 15]
    col_sums = [13, 17, 15]
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(5.2, 4.2)
        for r in range(3):
            for c in range(3):
                y = 2 - r
                fc = T["steel_lt"] if (mode == "sol" and (r + c) % 2 == 0) else T["surface"]
                ax.add_patch(Rectangle((c, y), 1, 1, fc=fc, ec=T["ink"], lw=2.3))
                if mode == "sol":
                    ax.text(c + 0.5, y + 0.5, str(grid_vals[r][c]), ha="center", va="center", color=T["ink"], fontsize=20)
        if mode == "prob":
            for i in range(3):
                ax.text(3.45, 2.5 - i, "→ ?", ha="left", va="center", color=T["gold"], fontsize=14)
                ax.text(i + 0.5, -0.45, "↓\n?", ha="center", va="top", color=T["gold"], fontsize=14)
            ax.text(1.5, 3.45, "Números del 1 al 9 (sin repetir)", ha="center", va="center", color=T["ink"], fontsize=12)
        else:
            for i, s in enumerate(row_sums):
                col = T["accent"] if i == 2 else T["gold"]
                ax.text(3.5, 2.5 - i, f"= {s}", ha="left", va="center", color=col, fontsize=15)
            for i, s in enumerate(col_sums):
                col = T["accent"] if i == 2 else T["gold"]
                ax.text(i + 0.5, -0.42, f"=\n{s}", ha="center", va="top", color=col, fontsize=14)
            ax.text(1.8, 3.45, "Ejemplo válido: 90 − 75 = 15", ha="center", va="center", color=T["accent"], fontsize=12.5)
        ax.set_xlim(-0.4, 4.6)
        ax.set_ylim(-1.15, 3.85)
        save_fig(fig, f"d06_reto_{mode}.png")


# =====================================================================
# 7. D07 FACIL: Escalera de 6 cuadritos (Benjamin 2015 #6)
# =====================================================================
def draw_d07_facil():
    squares = [(0, 0), (1, 0), (2, 0), (0.5, 1), (1.5, 1), (1.0, 2)]
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(5.4, 3.8)
        for (x, y) in squares:
            ax.add_patch(Rectangle((x, y), 1, 1, fc=T["gold_lt"] if mode == "prob" else T["surface"], ec=T["ink"], lw=2.2))
        if mode == "prob":
            dim_arrow(ax, (0, -0.35), (1, -0.35), "1 cm", T, offset=(0, -0.38), color=T["gold"], fontsize=12)
            ax.set_xlim(-0.6, 3.6)
            ax.set_ylim(-1.05, 3.4)
        else:
            h_segs = [((0, 0), (3, 0)), ((0, 1), (0.5, 1)), ((0.5, 2), (1.0, 2)), ((1.0, 3), (2.0, 3)), ((2.0, 2), (2.5, 2)), ((2.5, 1), (3.0, 1))]
            v_segs = [((0, 0), (0, 1)), ((0.5, 1), (0.5, 2)), ((1.0, 2), (1.0, 3)), ((2.0, 2), (2.0, 3)), ((2.5, 1), (2.5, 2)), ((3.0, 0), (3.0, 1))]
            for p1, p2 in h_segs:
                ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=T["steel"], lw=4.5, solid_capstyle="round")
            for p1, p2 in v_segs:
                ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=T["gold"], lw=4.5, solid_capstyle="round")
            ax.text(1.5, -0.45, "Horizontales (celeste): 3 abajo + 3 arriba = 6 cm", ha="center", color=T["steel"], fontsize=10.5)
            ax.text(1.5, -0.92, "Verticales (dorado): 3 izq. + 3 der. = 6 cm  →  12 cm", ha="center", color=T["gold"], fontsize=10.5)
            ax.set_xlim(-0.7, 3.7)
            ax.set_ylim(-1.3, 3.45)
        save_fig(fig, f"d07_facil_{mode}.png")


# =====================================================================
# 8. D09 FACIL: Balanzas de Rita y Dita (Benjamin 2015 #4)
# =====================================================================
def draw_balance(ax, cx, left_items, right_items, T):
    ax.add_patch(Polygon([(cx - 0.35, -0.5), (cx + 0.35, -0.5), (cx, 0.0)], fc=T["ink"], ec=T["ink"]))
    ax.plot([cx - 1.9, cx + 1.9], [0.0, 0.0], color=T["ink"], lw=3.5, solid_capstyle="round")
    for sx in (-1.35, 1.35):
        ax.plot([cx + sx - 0.72, cx + sx + 0.72], [0.12, 0.12], color=T["ink"], lw=2.5)

    def draw_items(items, center_x):
        n = len(items)
        offsets = [0.0] if n == 1 else [-0.52, 0.52]
        for (lbl, col, tc, shape), off in zip(items, offsets):
            px = center_x + off
            if shape == "box":
                ax.add_patch(FancyBboxPatch((px - 0.40, 0.2), 0.80, 0.68,
                                            boxstyle="round,pad=0.04,rounding_size=0.1",
                                            fc=col, ec=T["ink"], lw=2.0))
                ax.text(px, 0.54, lbl, ha="center", va="center", color=tc, fontsize=10.5)
            else:
                rad = 0.46 if "\n" in lbl else 0.38
                fs = 8.6 if "\n" in lbl else 10.0
                ax.add_patch(Circle((px, 0.16 + rad), rad, fc=col, ec=T["ink"], lw=2.0))
                ax.text(px, 0.16 + rad, lbl, ha="center", va="center", color=tc, fontsize=fs)
    draw_items(left_items, cx - 1.35)
    draw_items(right_items, cx + 1.35)


def draw_d09_facil():
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(6.8, 2.75)
        if mode == "prob":
            draw_balance(ax, 0.0, [("Rita", T["gold_bright"], "#162D59", "c"), ("Dita", T["coral"], "#FFFFFF", "c")],
                         [("8 kg", "#162D59", "#FAF4EA", "box")], T)
            draw_balance(ax, 5.1, [("Rita", T["gold_bright"], "#162D59", "c"), ("2 kg", T["steel"], "#FFFFFF", "box")],
                         [("Dita", T["coral"], "#FFFFFF", "c")], T)
        else:
            draw_balance(ax, 0.0, [("Rita\n3 kg", T["gold_bright"], "#162D59", "c"), ("Dita\n5 kg", T["accent"], "#162D59", "c")],
                         [("8 kg", T["surface_alt"], "#FAF4EA", "box")], T)
            draw_balance(ax, 5.1, [("Rita\n3 kg", T["gold_bright"], "#162D59", "c"), ("2 kg", T["steel"], "#162D59", "box")],
                         [("Dita\n5 kg", T["accent"], "#162D59", "c")], T)
            ax.text(2.55, -0.95, "3 kg + 5 kg = 8 kg    y    3 kg + 2 kg = 5 kg", ha="center", color=T["accent"], fontsize=12)
        ax.set_xlim(-2.5, 7.6)
        ax.set_ylim(-1.3, 1.38)
        save_fig(fig, f"d09_facil_{mode}.png")


# =====================================================================
# 9. D09 RETO: Zigzag de 7 triangulos equilateros (Benjamin 2017 #8)
# =====================================================================
def draw_d09_reto():
    bases = [2.6, 2.0, 4.4, 2.4, 1.6, 2.2, 4.8]
    dirs = [1, -1, 1, 1, -1, -1, 1]
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(6.6, 3.2)
        x = 0.0
        xs, ys = [0.0], [0.0]
        for idx, (b, d) in enumerate(zip(bases, dirs)):
            xm = x + b / 2
            ym = d * b * math.sqrt(3) / 2
            tri = Polygon([(x, 0), (x + b, 0), (xm, ym)],
                          fc=T["gold_lt"] if (mode == "sol" and idx % 2 == 0) else (T["steel_lt"] if mode == "sol" else "none"),
                          ec="none", alpha=0.8)
            ax.add_patch(tri)
            xs.extend([xm, x + b])
            ys.extend([ym, 0.0])
            if mode == "sol" and idx == 2:
                ax.text(x + b / 2, -0.62, "a", ha="center", color=T["steel"], fontsize=11.5)
                ax.text(x + b * 0.22, ym * 0.55, "a", ha="center", color=T["gold"], fontsize=11.5)
                ax.text(x + b * 0.78, ym * 0.55, "a", ha="center", color=T["gold"], fontsize=11.5)
            x += b
        ax.plot([0, 20], [0, 0], "--", color=T["steel"], lw=2.3)
        ax.plot(xs, ys, color=T["gold"] if mode == "sol" else T["ink"], lw=3.2, solid_joinstyle="round")
        dim_arrow(ax, (0, -3.1), (20, -3.1), "Línea punteada = 20 cm", T, offset=(0, -0.88), color=T["steel"], fontsize=11.5)
        if mode == "sol":
            ax.text(10, 4.7, "En cada triángulo: zigzag = 2 × base  →  2 × 20 = 40 cm",
                    ha="center", color=T["accent"], fontsize=11.5)
        ax.set_xlim(-0.8, 20.8)
        ax.set_ylim(-4.65, 5.25)
        save_fig(fig, f"d09_reto_{mode}.png")


# =====================================================================
# 10. D11 FACIL: Cuadricula 3x6 de colores (Benjamin 2017 #9)
# =====================================================================
def draw_d11_facil():
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(5.6, 3.2)
        for r in range(3):
            for c in range(6):
                if mode == "prob":
                    fc = T["surface"]
                else:
                    fc = T["steel"] if c < 2 else (T["gold_bright"] if c < 5 else T["coral"])
                ax.add_patch(Rectangle((c, 2 - r), 1, 1, fc=fc, ec=T["ink"], lw=2.2))
        if mode == "sol":
            ax.text(1.0, -0.45, "6 azules (1/3)", ha="center", color=T["steel"], fontsize=10.5)
            ax.text(3.5, -0.45, "9 amarillos (1/2)", ha="center", color=T["gold"], fontsize=10.5)
            ax.text(5.5, -0.45, "3 rojos", ha="center", color=T["coral"], fontsize=10.5)
            ax.set_ylim(-0.88, 3.35)
        else:
            ax.text(3.0, -0.42, "3 × 6 = 18 cuadritos", ha="center", color=T["muted"], fontsize=11)
            ax.set_ylim(-0.75, 3.35)
        ax.set_xlim(-0.35, 6.35)
        save_fig(fig, f"d11_facil_{mode}.png")


# =====================================================================
# 11. D12 FACIL: Cubo desdoblado de Hansel (Benjamin 2015 #12)
# =====================================================================
def draw_d12_facil():
    cells = [(0, 1, "1"), (1, 1, "2"), (2, 1, "3"), (3, 1, "4"), (1, 2, "5"), (2, 0, "6")]
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        pair_colors = {
            "1": T["steel_lt"], "3": T["steel_lt"],
            "2": T["gold_lt"], "4": T["gold_lt"],
            "5": T["accent_lt"], "6": T["accent_lt"],
        }
        fig, ax = new_fig(5.4, 3.8)
        for c, r, num in cells:
            fc = T["surface"] if mode == "prob" else pair_colors[num]
            ax.add_patch(Rectangle((c, r), 1, 1, fc=fc, ec=T["ink"], lw=2.4))
            ax.text(c + 0.5, r + 0.5, num, ha="center", va="center", color=T["ink"], fontsize=20)
        if mode == "sol":
            ax.text(2.0, -0.55, "Opuestas:  (1+3 = 4)   (2+4 = 6)   (5+6 = 11)",
                    ha="center", va="center", color=T["accent"], fontsize=11.5)
            ax.set_ylim(-0.95, 3.3)
        else:
            ax.set_ylim(-0.3, 3.3)
        ax.set_xlim(-0.4, 4.4)
        save_fig(fig, f"d12_facil_{mode}.png")


# =====================================================================
# 12. D14 FACIL: Tabla de sumas con mancha (Benjamin 2017 #1)
# =====================================================================
def draw_d14_facil():
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(5.4, 3.4)
        headers = ["+", "11", "7", "2"]
        row1 = ["6", "17", "13", "8"]
        row2 = ["8", "19", "15", "10"]
        for c, h in enumerate(headers):
            fc = T["steel_lt"] if c > 0 else T["surface_alt"]
            ax.add_patch(Rectangle((c, 2), 1, 1, fc=fc, ec=T["ink"], lw=2.0))
            ax.text(c + 0.5, 2.5, h, ha="center", va="center", color=T["ink"], fontsize=17)
        for c, v in enumerate(row1):
            fc = T["steel_lt"] if c == 0 else T["surface"]
            ax.add_patch(Rectangle((c, 1), 1, 1, fc=fc, ec=T["ink"], lw=2.0))
            ax.text(c + 0.5, 1.5, v, ha="center", va="center", color=T["ink"], fontsize=17)
        for c, v in enumerate(row2):
            fc = T["accent_lt"] if (mode == "sol" and c in (0, 2)) else T["surface"]
            ax.add_patch(Rectangle((c, 0), 1, 1, fc=fc, ec=T["ink"], lw=2.0))
            if mode == "sol":
                col = T["accent"] if c in (0, 2) else T["ink"]
                ax.text(c + 0.5, 0.5, v, ha="center", va="center", color=col, fontsize=18)
            else:
                if c == 3:
                    ax.text(c + 0.5, 0.5, v, ha="center", va="center", color=T["ink"], fontsize=17)
        if mode == "prob":
            angles = np.linspace(0, 2 * np.pi, 100)
            rx = 0.96 + 0.12 * np.sin(5 * angles) + 0.08 * np.cos(3 * angles)
            ry = 0.58 + 0.10 * np.cos(4 * angles)
            bx = 1.02 + rx * np.cos(angles)
            by = 0.48 + ry * np.sin(angles)
            ax.add_patch(Polygon(np.column_stack([bx, by]), fc=T["ink_blot"], ec=T["ink_blot"], alpha=0.94, zorder=4))
            ax.text(2.5, 0.5, "★", ha="center", va="center", color=T["gold_bright"], fontsize=28, zorder=6)
        else:
            ax.text(2.0, -0.55, "8 + 2 = 10   →   ★ = 8 + 7 = 15",
                    ha="center", va="center", color=T["accent"], fontsize=12.5)
        ax.set_xlim(-0.4, 4.4)
        ax.set_ylim(-0.95, 3.35)
        save_fig(fig, f"d14_facil_{mode}.png")


# =====================================================================
# 13. D15 RETO: Rectangulo 7x11 con dos circulos (Benjamin 2018 #11)
# =====================================================================
def draw_d15_reto():
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(6.2, 3.8)
        ax.add_patch(Rectangle((0, 0), 11, 7, fc=T["surface"], ec=T["ink"], lw=2.6))
        ax.add_patch(Circle((3.5, 3.5), 3.5, fc=T["steel_lt"] if mode == "prob" else "none",
                            ec=T["steel"], lw=2.6, alpha=0.65 if mode == "prob" else 1.0))
        ax.add_patch(Circle((7.5, 3.5), 3.5, fc=T["gold_lt"] if mode == "prob" else "none",
                            ec=T["gold"], lw=2.6, alpha=0.65 if mode == "prob" else 1.0))
        dim_arrow(ax, (-0.75, 0), (-0.75, 7), "7", T, offset=(-0.55, 0), color=T["ink"], fontsize=13)
        dim_arrow(ax, (0, -0.75), (11, -0.75), "11", T, offset=(0, -0.55), color=T["ink"], fontsize=13)
        if mode == "sol":
            ax.plot([3.5, 7.5], [3.5, 3.5], "o", color=T["coral"], ms=8, zorder=6)
            ax.plot([0, 3.5], [3.5, 3.5], "--", color=T["steel"], lw=2.2)
            ax.plot([7.5, 11], [3.5, 3.5], "--", color=T["gold"], lw=2.2)
            ax.plot([3.5, 7.5], [3.5, 3.5], "-", color=T["accent"], lw=4.0)
            ax.text(1.75, 4.15, "r = 3.5", ha="center", color=T["steel"], fontsize=11)
            ax.text(9.25, 4.15, "r = 3.5", ha="center", color=T["gold"], fontsize=11)
            ax.text(5.5, 4.3, "4", ha="center", color=T["accent"], fontsize=14,
                    bbox=dict(boxstyle="round,pad=0.22", fc=T["accent_lt"], ec=T["accent"], lw=1.5))
        ax.set_xlim(-1.9, 11.8)
        ax.set_ylim(-1.9, 7.7)
        save_fig(fig, f"d15_reto_{mode}.png")


# =====================================================================
# 14. D17 FACIL: Cuadrado 10 cm con cuadrado inscrito (Benjamin 2016 #3)
# =====================================================================
def draw_d17_facil():
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(4.6, 4.2)
        ax.add_patch(Rectangle((0, 0), 10, 10, fc=T["surface"], ec=T["ink"], lw=2.6))
        inner = Polygon([(5, 0), (10, 5), (5, 10), (0, 5)],
                        fc=T["accent_lt"] if mode == "sol" else T["steel"],
                        ec=T["accent"] if mode == "sol" else T["ink"], lw=2.3, alpha=0.9)
        ax.add_patch(inner)
        dim_arrow(ax, (0, -0.9), (10, -0.9), "10 cm", T, offset=(0, -0.7), color=T["ink"], fontsize=12)
        if mode == "sol":
            ax.plot([5, 5], [0, 10], "--", color=T["gold"], lw=1.9)
            ax.plot([0, 10], [5, 5], "--", color=T["gold"], lw=1.9)
            ax.text(5, 11.1, "4 triángulos de 8 = mitad = 50 cm²", ha="center", color=T["accent"], fontsize=11.5)
            ax.set_ylim(-2.2, 12.0)
        else:
            ax.set_ylim(-2.2, 10.8)
        ax.set_xlim(-1.0, 11.0)
        save_fig(fig, f"d17_facil_{mode}.png")


# =====================================================================
# 15. D19 FACIL: Tiras de madera traslapadas (Benjamin 2015 #5)
# =====================================================================
def draw_d19_facil():
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(6.6, 3.3)
        ax.add_patch(Rectangle((0, 1.85), 6.0, 0.55, fc=T["gold_lt"], ec=T["ink"], lw=2.0))
        ax.add_patch(Rectangle((4.0, 1.85), 6.0, 0.55, fc=T["steel_lt"], ec=T["ink"], lw=2.0))
        ax.add_patch(Rectangle((4.0, 1.85), 2.0, 0.55, fc=T["gold_bright"], ec=T["ink"], lw=2.0, hatch="///", alpha=0.8))
        dim_arrow(ax, (4.0, 2.68), (6.0, 2.68), "10 cm", T, offset=(0, 0.36), color=T["coral"], fontsize=11)
        dim_arrow(ax, (0.0, 1.52), (10.0, 1.52), "50 cm", T, offset=(0, -0.36), color=T["ink"], fontsize=11)

        ax.add_patch(Rectangle((0, -0.85), 6.0, 0.55, fc=T["gold_lt"], ec=T["ink"], lw=2.0))
        ax.add_patch(Rectangle((5.2, -0.85), 6.0, 0.55, fc=T["steel_lt"], ec=T["ink"], lw=2.0))
        ax.add_patch(Rectangle((5.2, -0.85), 0.8, 0.55, fc=T["accent"] if mode == "sol" else T["coral_lt"], ec=T["ink"], lw=2.0, hatch="///"))
        lbl2 = "4 cm" if mode == "sol" else "? cm"
        col2 = T["accent"] if mode == "sol" else T["coral"]
        dim_arrow(ax, (5.2, -0.02), (6.0, -0.02), lbl2, T, offset=(0, 0.38), color=col2, fontsize=11.5)
        dim_arrow(ax, (0.0, -1.18), (11.2, -1.18), "56 cm", T, offset=(0, -0.36), color=T["ink"], fontsize=11)

        if mode == "sol":
            ax.text(5.6, 3.65, "Cada tira mide 30 cm   (30 + 30 = 60 cm)", ha="center", va="center", color=T["accent"], fontsize=11.5)
        ax.set_xlim(-0.5, 11.7)
        ax.set_ylim(-1.95, 4.05 if mode == "sol" else 3.45)
        save_fig(fig, f"d19_facil_{mode}.png")


# =====================================================================
# 16. D20 RETO: Flor de 8 semicirculos de radio 1 cm (Escolar 2018 #12)
# =====================================================================
def draw_d20_reto():
    def arc_pts(cx, cy, r, a1, a2, n=40):
        ang = np.linspace(math.radians(a1), math.radians(a2), n)
        return np.column_stack([cx + r * np.cos(ang), cy + r * np.sin(ang)])

    segs = [
        arc_pts(-1, -2, 1, 180, 360),
        arc_pts(1, -2, 1, 180, 0),
        arc_pts(2, -1, 1, -90, 90),
        arc_pts(2, 1, 1, -90, -270),
        arc_pts(1, 2, 1, 0, 180),
        arc_pts(-1, 2, 1, 0, -180),
        arc_pts(-2, 1, 1, 90, 270),
        arc_pts(-2, -1, 1, 90, -90),
    ]
    pts = np.vstack(segs)

    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(4.6, 4.4)
        if mode == "prob":
            ax.add_patch(Polygon(pts, fc=T["steel_lt"], ec=T["ink"], lw=2.6))
        else:
            ax.add_patch(Rectangle((-2, -2), 4, 4, fc=T["steel_lt"], ec=T["ink"], lw=2.4, ls="--"))
            for (cx, cy, a1, a2) in [(1, -2, 0, 180), (2, 1, 90, 270), (-1, 2, 180, 360), (-2, -1, -90, 90)]:
                ax.add_patch(Wedge((cx, cy), 1, a1, a2, fc=T["accent_lt"], ec=T["accent"], lw=2.2))
            for s in (segs[0], segs[2], segs[4], segs[6]):
                ax.plot(s[:, 0], s[:, 1], "--", color=T["muted"], lw=1.6)
            dim_arrow(ax, (-2, -3.35), (2, -3.35), "4 cm", T, offset=(0, -0.45), color=T["gold"], fontsize=12)
            ax.text(0, 3.45, "Reacomodados = cuadrado de 4 × 4 = 16 cm²", ha="center", color=T["accent"], fontsize=10.5)
        for vx, vy in [(-2, -2), (2, -2), (2, 2), (-2, 2)]:
            ax.plot(vx, vy, "o", color=T["gold_bright"] if mode == "sol" else T["ink"], mec=T["ink"], ms=8, zorder=6)
        ax.set_xlim(-3.5, 3.5)
        ax.set_ylim(-4.15 if mode == "sol" else -3.4, 3.95 if mode == "sol" else 3.4)
        save_fig(fig, f"d20_reto_{mode}.png")


# =====================================================================
# 17. D22 FACIL: Dos rectangulos paralelos (Escolar 2017 #10)
# =====================================================================
def draw_d22_facil():
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(6.0, 3.8)
        ax.add_patch(Rectangle((0, 0), 11, 6.5, fc=T["steel_lt"] if mode == "sol" else T["surface"], ec=T["steel"], lw=2.8))
        ax.add_patch(Rectangle((2.2, 2.0), 5.8, 3.0, fc=T["surface"], ec=T["gold"] if mode == "sol" else T["coral"], lw=2.8))
        dim_arrow(ax, (0, 3.5), (2.2, 3.5), "3 m", T, offset=(0, 0.45), color=T["ink"], fontsize=11)
        dim_arrow(ax, (8.0, 3.5), (11.0, 3.5), "4 m", T, offset=(0, 0.45), color=T["ink"], fontsize=11)
        dim_arrow(ax, (5.1, 5.0), (5.1, 6.5), "2 m", T, offset=(0.82, 0), color=T["ink"], fontsize=11)
        dim_arrow(ax, (5.1, 0.0), (5.1, 2.0), "3 m", T, offset=(0.82, 0), color=T["ink"], fontsize=11)
        if mode == "sol":
            ax.text(5.5, -0.78, "Base: +7 m (×2 = +14 m)  |  Alto: +5 m (×2 = +10 m)  →  +24 m",
                    ha="center", color=T["accent"], fontsize=10.5)
            ax.set_ylim(-1.25, 7.1)
        else:
            ax.set_ylim(-0.5, 7.1)
        ax.set_xlim(-0.5, 11.5)
        save_fig(fig, f"d22_facil_{mode}.png")


# =====================================================================
# 18. D22 RETO: Suma vertical X + X + YY = ZZZ (Benjamin 2015 #9)
# =====================================================================
def draw_d22_reto():
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(5.2, 3.4)

        def draw_sum(ox, lines, color_hi):
            ys = [2.4, 1.65, 0.9, 0.0]
            for i, txt in enumerate(lines):
                if i == 3:
                    ax.plot([ox - 1.15, ox + 1.15], [0.48, 0.48], color=T["ink"], lw=2.8)
                col = color_hi if i == 3 else T["ink"]
                ax.text(ox + 0.95, ys[i], txt, ha="right", va="center", color=col,
                        fontsize=26, family="DejaVu Sans Mono")
            ax.text(ox - 0.85, 1.65, "+", ha="center", va="center", color=T["muted"], fontsize=22)
            ax.text(ox - 0.85, 0.9, "+", ha="center", va="center", color=T["muted"], fontsize=22)

        if mode == "prob":
            draw_sum(0.0, ["X", "X", "Y Y", "Z Z Z"], color_hi=T["gold"])
            ax.set_xlim(-2.2, 2.2)
            ax.set_ylim(-0.5, 3.0)
        else:
            draw_sum(-1.8, ["X", "X", "Y Y", "Z Z Z"], color_hi=T["muted"])
            ax.annotate("", xy=(0.45, 1.25), xytext=(-0.35, 1.25),
                        arrowprops=dict(arrowstyle="-|>,head_width=0.35,head_length=0.5", color=T["gold"], lw=3))
            draw_sum(2.1, ["6", "6", "9 9", "1 1 1"], color_hi=T["accent"])
            ax.text(0.15, -0.75, "Z = 1,   Y = 9,   X = 6", ha="center", color=T["accent"], fontsize=14)
            ax.set_xlim(-3.5, 3.8)
            ax.set_ylim(-1.15, 3.0)
        save_fig(fig, f"d22_reto_{mode}.png")


# =====================================================================
# 19. D25 RETO: Cuadrado doblado al centro (Eliminatorio 2015 #15)
# =====================================================================
def draw_d25_reto():
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(4.8, 4.2)
        if mode == "prob":
            pent = Polygon([(0, 0), (4, 0), (4, 2), (2, 4), (0, 4)], fc=T["steel_lt"], ec=T["ink"], lw=2.6)
            ax.add_patch(pent)
            flap = Polygon([(4, 2), (2, 4), (2, 2)], fc=T["gold_bright"], ec=T["ink"], lw=2.2, alpha=0.85)
            ax.add_patch(flap)
            ax.plot([2, 4, 4], [4, 4, 2], "--", color=T["muted"], lw=1.8)
            ax.plot(2, 2, "o", color=T["coral"], ms=7.5, zorder=6)
            ax.text(2.0, 1.55, "Centro", ha="center", color=T["ink"], fontsize=10.5)
        else:
            ax.add_patch(Rectangle((0, 0), 4, 4, fc=T["steel_lt"], ec=T["ink"], lw=2.6))
            lost = Polygon([(2, 4), (4, 4), (4, 2)], fc=T["gold_bright"], ec=T["ink"], lw=2.4)
            ax.add_patch(lost)
            for (p1, p2) in [((2, 0), (2, 4)), ((0, 2), (4, 2)),
                             ((0, 2), (2, 0)), ((2, 0), (4, 2)),
                             ((4, 2), (2, 4)), ((2, 4), (0, 2))]:
                ax.plot([p1[0], p2[0]], [p1[1], p2[1]], "--", color=T["ink"], lw=1.6)
            ax.text(3.35, 3.35, "1", ha="center", va="center", color="#162D59", fontsize=16)
            ax.text(2.0, -0.65, "Cada 1/8 vale 1  →  Área del cuadrado = 8", ha="center", color=T["accent"], fontsize=11.5)
        ax.set_xlim(-0.5, 4.5)
        ax.set_ylim(-1.1 if mode == "sol" else -0.45, 4.55)
        save_fig(fig, f"d25_reto_{mode}.png")


# =====================================================================
# 20. D27 FACIL: Rectangulo cortado -> cuadrado 144 cm2 (Eliminatorio 2014 #2)
# =====================================================================
def draw_d27_facil():
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(6.6, 3.0)
        ax.add_patch(Rectangle((0, 0.75), 6.0, 1.5, fc=T["steel_lt"], ec=T["ink"], lw=2.4))
        ax.plot([3.0, 3.0], [0.75, 2.25], "--", color=T["coral"], lw=2.2)
        ax.annotate("", xy=(8.1, 1.5), xytext=(6.6, 1.5),
                    arrowprops=dict(arrowstyle="-|>,head_width=0.35,head_length=0.5", color=T["gold"], lw=2.8))
        ax.add_patch(Rectangle((8.6, 0.0), 3.0, 3.0, fc=T["gold_lt"], ec=T["ink"], lw=2.4))
        if mode == "prob":
            ax.text(10.1, 1.5, "144 cm²", ha="center", va="center", color=T["ink"], fontsize=13.5)
        else:
            ax.plot([8.6, 11.6], [1.5, 1.5], "--", color=T["coral"], lw=2.2)
            ax.text(10.1, 3.38, "12 cm", ha="center", color=T["gold"], fontsize=11.5)
            ax.text(12.25, 0.75, "6", ha="center", color=T["gold"], fontsize=11.5)
            ax.text(12.25, 2.25, "6", ha="center", color=T["gold"], fontsize=11.5)
            ax.text(1.5, 1.5, "12 × 6", ha="center", va="center", color=T["ink"], fontsize=11)
            ax.text(4.5, 1.5, "12 × 6", ha="center", va="center", color=T["ink"], fontsize=11)
            dim_arrow(ax, (0, 2.65), (6.0, 2.65), "24 cm", T, offset=(0, 0.42), color=T["accent"], fontsize=11.5)
            dim_arrow(ax, (-0.45, 0.75), (-0.45, 2.25), "6 cm", T, offset=(-0.68, 0), color=T["accent"], fontsize=11)
            ax.text(3.0, 0.02, "Perímetro = 2(24 + 6) = 60 cm", ha="center", color=T["accent"], fontsize=11.5)
        ax.set_xlim(-1.65, 12.9)
        ax.set_ylim(-0.4, 3.85)
        save_fig(fig, f"d27_facil_{mode}.png")


# =====================================================================
# 21. D29 FACIL: 3 canguros en 7 cuadritos (Benjamin 2015 #10)
# =====================================================================
def draw_d29_facil():
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(6.6, 2.5)
        if mode == "prob":
            for k in range(3):
                cx = -2.35 + k * 0.72
                ax.add_patch(Circle((cx, 0.5), 0.30, fc=T["gold_bright"], ec=T["ink"], lw=2.0))
                ax.text(cx, 0.5, "C", ha="center", va="center", color="#162D59", fontsize=13)
            for i in range(7):
                ax.add_patch(Rectangle((i, 0), 1, 1, fc=T["surface"], ec=T["ink"], lw=2.3))
            ax.text(3.5, -0.45, "7 cuadritos  (sin dos canguros vecinos)", ha="center", color=T["muted"], fontsize=11)
            ax.set_xlim(-2.9, 7.3)
            ax.set_ylim(-0.85, 1.35)
        else:
            for i in range(7):
                occ = i in (0, 2, 4)
                ax.add_patch(Rectangle((i, 0.4), 1, 1, fc=T["accent_lt"] if occ else T["surface"], ec=T["ink"], lw=2.3))
                ax.text(i + 0.5, 1.68, str(i + 1), ha="center", color=T["muted"], fontsize=11)
                if occ:
                    ax.add_patch(Circle((i + 0.5, 0.9), 0.32, fc=T["accent"], ec=T["ink"], lw=2.0))
                    ax.text(i + 0.5, 0.9, "C", ha="center", va="center", color="#162D59", fontsize=13)
            ax.text(3.5, -0.18, "Iniciando en 1: (6)  |  en 2: (3)  |  en 3: (1)  →  10 formas",
                    ha="center", color=T["accent"], fontsize=11)
            ax.set_xlim(-0.4, 7.4)
            ax.set_ylim(-0.55, 2.05)
        save_fig(fig, f"d29_facil_{mode}.png")


# =====================================================================
# 22. D30 FACIL: 4 pelotas A, B, C, D en 2 balanzas (Escolar 2018 #7)
# =====================================================================
def draw_d30_facil():
    for mode in ("prob", "sol"):
        T = THEMES[mode]
        fig, ax = new_fig(6.8, 3.0)
        tc_dark = "#162D59"
        tc_light = "#FFFFFF"
        a_col = T["steel"]
        b_col = T["gold_bright"]
        c_col = T["coral"]
        d_col = T["accent"]
        tc_a = tc_dark if mode == "sol" else tc_light
        tc_c = tc_dark if mode == "sol" else tc_light
        tc_d = tc_dark if mode == "sol" else tc_light
        draw_balance(ax, 0.0, [("A", a_col, tc_a, "c"), ("B", b_col, tc_dark, "c")],
                     [("C", c_col, tc_c, "c"), ("D", d_col, tc_d, "c")], T)
        draw_balance(ax, 5.1, [("B", b_col, tc_dark, "c"), ("D", d_col, tc_d, "c")],
                     [("C", c_col, tc_c, "c")], T)
        if mode == "sol":
            ax.text(2.55, -0.95, "Caso 1: A=400, B=100, C=300, D=200   (A = 2×D)", ha="center", color=T["ink"], fontsize=10.8)
            ax.text(2.55, -1.42, "Caso 2: A=200, B=300, C=400, D=100   (A = 2×D)", ha="center", color=T["accent"], fontsize=10.8)
            ax.set_ylim(-1.8, 1.38)
        else:
            ax.text(2.55, -0.95, "Pesos disponibles:  100 g,  200 g,  300 g  y  400 g", ha="center", color=T["muted"], fontsize=11)
            ax.set_ylim(-1.3, 1.38)
        ax.set_xlim(-2.5, 7.6)
        save_fig(fig, f"d30_facil_{mode}.png")


if __name__ == "__main__":
    generators = [
        draw_d01_reto, draw_d03_facil, draw_d03_reto, draw_d05_reto,
        draw_d06_facil, draw_d06_reto, draw_d07_facil, draw_d09_facil,
        draw_d09_reto, draw_d11_facil, draw_d12_facil, draw_d14_facil,
        draw_d15_reto, draw_d17_facil, draw_d19_facil, draw_d20_reto,
        draw_d22_facil, draw_d22_reto, draw_d25_reto, draw_d27_facil,
        draw_d29_facil, draw_d30_facil,
    ]
    for fn in generators:
        fn()
    files = sorted(f for f in os.listdir(OUT) if f.endswith(".png"))
    print(f"OK: {len(files)} figuras OMMNL 2026 (Modo Dia + Modo Noche) generadas en {OUT}")
