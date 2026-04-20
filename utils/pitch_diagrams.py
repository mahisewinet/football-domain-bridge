"""
Pitch diagram drawing functions for the Tactical Encyclopedia tab.
Each function returns a matplotlib Figure ready for st.pyplot().
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from mplsoccer import Pitch

# ── Colour palette ─────────────────────────────────────────────────────────────
PITCH_COLOR = "#1a4d2b"
LINE_COLOR  = "white"
FIG_BG      = "#0d1f14"
ATK_COLOR   = "#4da6ff"   # blue  — attackers
DEF_COLOR   = "#ff6b6b"   # red   — defenders
HIGHLIGHT   = "#ffd700"   # gold  — zones / annotations


# ── Helpers ────────────────────────────────────────────────────────────────────

def _pitch(figsize=(8, 5)):
    p = Pitch(pitch_type="statsbomb", pitch_color=PITCH_COLOR,
              line_color=LINE_COLOR, line_zorder=2)
    fig, ax = p.draw(figsize=figsize)
    fig.patch.set_facecolor(FIG_BG)
    return fig, ax, p


def _two_pitches(figsize=(12, 5)):
    """Returns (fig, ax_left, ax_right, pitch) for side-by-side diagrams."""
    fig, axes = plt.subplots(1, 2, figsize=figsize)
    fig.patch.set_facecolor(FIG_BG)
    p = Pitch(pitch_type="statsbomb", pitch_color=PITCH_COLOR,
              line_color=LINE_COLOR, line_zorder=2)
    p.draw(ax=axes[0])
    p.draw(ax=axes[1])
    return fig, axes[0], axes[1], p


# ── Diagram functions ──────────────────────────────────────────────────────────

def draw_positional_play():
    fig, ax, _ = _pitch()
    bands = [
        (0,  16, "Left Wide",        "#ffd700"),
        (16, 32, "Left\nHalf-Space", "#ff9f40"),
        (32, 48, "Central",          "#ffd700"),
        (48, 64, "Right\nHalf-Space","#ff9f40"),
        (64, 80, "Right Wide",       "#ffd700"),
    ]
    for y0, y1, label, color in bands:
        ax.fill_between([0, 120], [y0, y0], [y1, y1], color=color, alpha=0.18, zorder=1)
        ax.text(60, (y0 + y1) / 2, label, color="white", fontsize=9,
                ha="center", va="center", fontweight="bold")
    ax.set_title("Positional Play — 5 Vertical Corridors", color="white", fontsize=12, pad=10)
    return fig


def draw_half_spaces():
    fig, ax, _ = _pitch()
    for y0, y1 in [(16, 32), (48, 64)]:
        ax.fill_between([0, 120], [y0, y0], [y1, y1], color=HIGHLIGHT, alpha=0.28, zorder=1)
        ax.text(60, (y0 + y1) / 2, "⚡ HALF-SPACE",
                color=HIGHLIGHT, fontsize=11, ha="center", va="center", fontweight="bold")
    for y0, y1, label in [(0, 16, "Wide"), (32, 48, "Central"), (64, 80, "Wide")]:
        ax.text(60, (y0 + y1) / 2, label, color="white", fontsize=8,
                ha="center", va="center", alpha=0.45)
    ax.set_title("Half-Spaces — The Most Dangerous Receiving Zones", color="white", fontsize=12, pad=10)
    return fig


def draw_build_up_transformation():
    fig, ax_l, ax_r, _ = _two_pitches()

    # ── Left: 4-3-3 out of possession ──
    gk   = ([5],  [40])
    def4 = ([22, 22, 22, 22], [15, 30, 50, 65])
    mid3 = ([45, 45, 45],     [25, 40, 55])
    fwd3 = ([80, 85, 80],     [15, 40, 65])
    ax_l.scatter(*gk,   color=HIGHLIGHT,   s=260, zorder=6, marker="*")
    ax_l.scatter(*def4, color=ATK_COLOR,   s=220, zorder=5)
    ax_l.scatter(*mid3, color=ATK_COLOR,   s=220, zorder=5)
    ax_l.scatter(*fwd3, color=ATK_COLOR,   s=220, zorder=5)
    ax_l.set_title("4-3-3  (Out of Possession)", color="white", fontsize=11, pad=8)

    # ── Right: 3-2-5 in possession ──
    cb3  = ([22, 22, 22],           [20, 40, 60])
    piv2 = ([40, 40],               [30, 50])
    fwd5 = ([75, 70, 75, 70, 75],   [5, 22, 40, 58, 75])
    ax_r.scatter(*gk,   color=HIGHLIGHT,   s=260, zorder=6, marker="*")
    ax_r.scatter(*cb3,  color=ATK_COLOR,   s=220, zorder=5)
    ax_r.scatter(*piv2, color=ATK_COLOR,   s=220, zorder=5)
    ax_r.scatter(*fwd5, color=ATK_COLOR,   s=220, zorder=5)
    ax_r.set_title("3-2-5  (In Possession)", color="white", fontsize=11, pad=8)

    fig.suptitle("Build-Up Shape Transformation", color="white", fontsize=13)

    from matplotlib.lines import Line2D
    legend_handles = [
        Line2D([0], [0], marker="*", color="w", markerfacecolor=HIGHLIGHT,
               markersize=11, label="Goalkeeper", markeredgewidth=0),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=ATK_COLOR,
               markersize=9,  label="Outfield player", markeredgewidth=0),
    ]
    fig.legend(handles=legend_handles, loc="lower center", ncol=2,
               facecolor="#0d3320", labelcolor="white", fontsize=9,
               framealpha=0.9, bbox_to_anchor=(0.5, 0.01))
    plt.tight_layout(rect=[0, 0.07, 1, 1])
    return fig


def draw_cover_shadows():
    fig, ax, _ = _pitch()

    ball_x, ball_y   = 35, 40
    press_x, press_y = 50, 50
    r1_x, r1_y       = 63, 58   # in shadow
    r2_x, r2_y       = 63, 20   # free

    # Shadow cone
    shadow = mpatches.Polygon(
        [(press_x, press_y), (r1_x + 12, r1_y + 9), (r1_x + 12, r1_y - 9)],
        color="red", alpha=0.22, zorder=1,
    )
    ax.add_patch(shadow)

    ax.scatter([ball_x], [ball_y],   color="white",    s=300, zorder=6)
    ax.scatter([press_x], [press_y], color=DEF_COLOR,  s=300, zorder=5)
    ax.scatter([r1_x], [r1_y],       color=ATK_COLOR,  s=220, zorder=5, alpha=0.4)
    ax.scatter([r2_x], [r2_y],       color=ATK_COLOR,  s=220, zorder=5)

    ax.text(ball_x,  ball_y - 4,  "Ball carrier",   color="white",    fontsize=8, ha="center")
    ax.text(press_x + 2, press_y + 3, "Presser",    color=DEF_COLOR,  fontsize=9)
    ax.text(r1_x + 2, r1_y + 2,  "❌ In shadow",   color="#ff9f40",  fontsize=9)
    ax.text(r2_x + 2, r2_y + 2,  "✓ Free",         color=ATK_COLOR,  fontsize=9)

    ax.plot([ball_x, r1_x], [ball_y, r1_y], color="red",      lw=1.5, linestyle="dashed",  alpha=0.6, zorder=4)
    ax.plot([ball_x, r2_x], [ball_y, r2_y], color=ATK_COLOR,  lw=1.8, linestyle="solid",   alpha=0.85, zorder=4)

    ax.scatter([], [], color="white",   s=180, label="Ball carrier", edgecolors="white", lw=1)
    ax.scatter([], [], color=DEF_COLOR, s=180, label="Presser (defender)", edgecolors="white", lw=1)
    ax.scatter([], [], color=ATK_COLOR, s=150, label="Receiver — shadowed", edgecolors="white", lw=1, alpha=0.35)
    ax.scatter([], [], color=ATK_COLOR, s=150, label="Receiver — free", edgecolors="white", lw=1)
    ax.legend(loc="lower left", facecolor="#0d3320", labelcolor="white", fontsize=8, framealpha=0.9)

    ax.set_title("Cover Shadow — Blocking Pass Lanes with Body Position", color="white", fontsize=12, pad=10)
    return fig


def draw_ppda():
    fig, ax, _ = _pitch()

    # Shade opponent half
    ax.fill_between([60, 120], [0, 0], [80, 80], color=ATK_COLOR, alpha=0.08, zorder=1)
    ax.text(90, 73, "Opponent half\n(passes counted here)", color=ATK_COLOR,
            fontsize=8, ha="center", alpha=0.85)

    # Example allowed passes
    for x0, y0, x1, y1 in [(65, 35, 73, 43), (73, 43, 81, 38), (81, 38, 76, 51)]:
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                    arrowprops=dict(arrowstyle="->", color="white", lw=1.5))
        ax.scatter([x0], [y0], color="white", s=55, zorder=5)

    # Defensive action
    ax.scatter([76], [51], color=DEF_COLOR, s=350, zorder=6, marker="X")
    ax.text(79, 54, "Defensive action\n(tackle / interception)", color=DEF_COLOR, fontsize=8)

    # Formula box
    ax.text(30, 40,
            "PPDA  =  Passes Allowed\n"
            "         ÷  Defensive Actions\n\n"
            "  < 8  →  High press\n"
            "  8–12 →  Mid press\n"
            " > 12  →  Low block",
            color="white", fontsize=10, ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.6", facecolor="#0d3320", alpha=0.85))

    from matplotlib.lines import Line2D
    legend_handles = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor="white",
               markersize=7, label="Allowed pass", markeredgewidth=0),
        Line2D([0], [0], marker="X", color="w", markerfacecolor=DEF_COLOR,
               markersize=9, label="Defensive action (tackle / intercept)", markeredgewidth=0),
    ]
    ax.legend(handles=legend_handles, loc="lower left", facecolor="#0d3320",
              labelcolor="white", fontsize=8, framealpha=0.9)

    ax.set_title("PPDA — Passes Per Defensive Action", color="white", fontsize=12, pad=10)
    return fig


def draw_compactness():
    fig, ax, _ = _pitch()

    def_xs = [35, 35, 35, 35, 50, 50, 50, 62, 62, 62]
    def_ys = [20, 35, 45, 60, 25, 40, 55, 30, 40, 52]
    ax.scatter(def_xs, def_ys, color=DEF_COLOR, s=250, zorder=5)

    x_min, x_max = min(def_xs) - 4, max(def_xs) + 4
    y_min, y_max = min(def_ys) - 6, max(def_ys) + 6
    rect = mpatches.Rectangle(
        (x_min, y_min), x_max - x_min, y_max - y_min,
        linewidth=2, edgecolor=HIGHLIGHT, facecolor="none", linestyle="--", zorder=4,
    )
    ax.add_patch(rect)

    # Horizontal compactness arrow
    ax.annotate("", xy=(x_max + 1, 40), xytext=(x_min - 1, 40),
                arrowprops=dict(arrowstyle="<->", color=HIGHLIGHT, lw=2))
    ax.text((x_min + x_max) / 2, y_min - 5, "Horizontal Compactness",
            color=HIGHLIGHT, fontsize=9, ha="center")

    # Vertical compactness arrow
    ax.annotate("", xy=(x_min - 6, y_max + 1), xytext=(x_min - 6, y_min - 1),
                arrowprops=dict(arrowstyle="<->", color=ATK_COLOR, lw=2))
    ax.text(x_min - 14, (y_min + y_max) / 2, "Vertical\nCompactness",
            color=ATK_COLOR, fontsize=9, ha="center", va="center")

    from matplotlib.lines import Line2D
    legend_handles = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor=DEF_COLOR,
               markersize=9, label="Defending player", markeredgewidth=0),
        mpatches.Patch(edgecolor=HIGHLIGHT, facecolor="none",
                       linestyle="--", linewidth=2, label="Compactness bounding box"),
        Line2D([0], [0], color=HIGHLIGHT, lw=2, label="Horizontal compactness"),
        Line2D([0], [0], color=ATK_COLOR, lw=2, label="Vertical compactness"),
    ]
    ax.legend(handles=legend_handles, loc="lower right", facecolor="#0d3320",
              labelcolor="white", fontsize=8, framealpha=0.9)

    ax.set_title("Defensive Compactness — Bounding Box Concept", color="white", fontsize=12, pad=10)
    return fig


def draw_defensive_line_height():
    fig, ax, _ = _pitch()

    ax.plot([70, 70], [0, 80], color=ATK_COLOR, lw=2.5, linestyle="--", zorder=3)
    ax.text(72, 74, "High Line", color=ATK_COLOR, fontsize=9, fontweight="bold")
    ax.text(72, 68, "risk: balls in behind", color=ATK_COLOR, fontsize=8, alpha=0.8)

    ax.plot([22, 22], [0, 80], color=DEF_COLOR, lw=2.5, linestyle="--", zorder=3)
    ax.text(24, 74, "Low Block", color=DEF_COLOR, fontsize=9, fontweight="bold")
    ax.text(24, 68, "concedes space", color=DEF_COLOR, fontsize=8, alpha=0.8)

    ax.annotate("", xy=(95, 58), xytext=(68, 58),
                arrowprops=dict(arrowstyle="->", color=HIGHLIGHT, lw=2.2))
    ax.text(81, 62, "In-behind\nthreat", color=HIGHLIGHT, fontsize=8, ha="center")

    ax.set_title("Defensive Line Height — High vs Low Trade-offs", color="white", fontsize=12, pad=10)
    return fig


def draw_man_marking_zonal():
    fig, ax_l, ax_r, _ = _two_pitches()

    atk_pos = [(85, 15), (90, 30), (88, 45), (90, 60), (85, 72)]

    # ── Left: man marking ──
    for ax_x, ay in atk_pos:
        ax_l.scatter([ax_x], [ay], color=ATK_COLOR, s=200, zorder=5)
        dx = ax_x - 9
        ax_l.scatter([dx], [ay], color=DEF_COLOR, s=200, zorder=5)
        ax_l.plot([dx, ax_x], [ay, ay], color="white", lw=1, alpha=0.4, linestyle=":")
    ax_l.set_title("Man Marking", color="white", fontsize=11, pad=8)
    ax_l.text(60, 6, "Defender tracks specific attacker", color="white", fontsize=8, ha="center")

    # ── Right: zonal ──
    zone_defs = [(80, 12), (80, 28), (80, 44), (80, 60), (80, 72)]
    for ax_x, ay in atk_pos:
        ax_r.scatter([ax_x], [ay], color=ATK_COLOR, s=200, zorder=5)
    for dx, dy in zone_defs:
        ax_r.scatter([dx], [dy], color=DEF_COLOR, s=200, zorder=5)
    for y_line in [16, 32, 48, 64]:
        ax_r.axhline(y=y_line, color="white", alpha=0.18, lw=1)
    ax_r.set_title("Zonal Marking", color="white", fontsize=11, pad=8)
    ax_r.text(60, 6, "Defender owns a zone, picks up whoever enters", color="white", fontsize=8, ha="center")

    fig.suptitle("Man-to-Man vs Zonal Marking", color="white", fontsize=13)

    from matplotlib.lines import Line2D
    legend_handles = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor=ATK_COLOR,
               markersize=9, label="Attacker", markeredgewidth=0),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=DEF_COLOR,
               markersize=9, label="Defender", markeredgewidth=0),
    ]
    fig.legend(handles=legend_handles, loc="lower center", ncol=2,
               facecolor="#0d3320", labelcolor="white", fontsize=9,
               framealpha=0.9, bbox_to_anchor=(0.5, 0.01))
    plt.tight_layout(rect=[0, 0.07, 1, 1])
    return fig


def draw_numbers_up():
    fig, ax, _ = _pitch()

    atk = [(75, 20), (80, 40), (75, 62)]
    dfn = [(87, 30), (87, 52)]

    for x, y in atk:
        ax.scatter([x], [y], color=ATK_COLOR, s=300, zorder=5)
    for x, y in dfn:
        ax.scatter([x], [y], color=DEF_COLOR, s=300, zorder=5)

    ax.text(68, 10, "3 Attackers", color=ATK_COLOR, fontsize=10, fontweight="bold")
    ax.text(88, 20, "2 Defenders", color=DEF_COLOR, fontsize=10, fontweight="bold")

    ax.annotate("", xy=(atk[1][0] - 2, atk[1][1] - 2), xytext=(atk[0][0] + 2, atk[0][1] + 2),
                arrowprops=dict(arrowstyle="->", color="white", lw=1.5, linestyle="dashed"))
    ax.annotate("", xy=(atk[2][0] - 2, atk[2][1] - 2), xytext=(atk[1][0] + 1, atk[1][1] + 1),
                arrowprops=dict(arrowstyle="->", color="white", lw=1.5, linestyle="dashed"))

    ax.set_title("Numbers Up — 3v2 Exploitation in Transition", color="white", fontsize=12, pad=10)
    return fig


def draw_xt_gained():
    fig, ax, _ = _pitch()

    zones = [
        (0,   40, 0,  80, "~0.01"),
        (40,  80, 16, 64, "~0.04"),
        (80, 102, 16, 64, "~0.10"),
        (102,120, 18, 62, "~0.35"),
    ]
    zone_colors = ["#1a4d2b", "#2d7a4f", "#5dbb7f", HIGHLIGHT]

    for (x0, x1, y0, y1, label), color in zip(zones, zone_colors):
        ax.fill_between([x0, x1], [y0, y0], [y1, y1], color=color, alpha=0.4, zorder=1)
        ax.text((x0 + x1) / 2, (y0 + y1) / 2, f"xT {label}",
                color="white", fontsize=9, ha="center", va="center", fontweight="bold")

    ax.annotate("", xy=(105, 35), xytext=(25, 35),
                arrowprops=dict(arrowstyle="->", color="white", lw=2.5))
    ax.text(65, 28, "Ball progression → xT gain", color="white", fontsize=9, ha="center")

    ax.set_title("Expected Threat (xT) — Value of Pitch Zones", color="white", fontsize=12, pad=10)
    return fig


def draw_recovery_run_geometry():
    fig, ax, _ = _pitch()

    ax.scatter([58], [65], color="white", s=220, zorder=6)
    ax.text(58, 69, "Ball lost", color="white", fontsize=8, ha="center")

    # Correct: goal-side inside run
    ax.scatter([52], [62], color=ATK_COLOR, s=220, zorder=5)
    ax.annotate("", xy=(18, 44), xytext=(52, 62),
                arrowprops=dict(arrowstyle="->", color=ATK_COLOR, lw=2.2))
    ax.text(28, 50, "✓ Goal-side\n(inside)", color=ATK_COLOR, fontsize=9)

    # Wrong: chasing the ball
    ax.scatter([63], [71], color=DEF_COLOR, s=220, zorder=5)
    ax.annotate("", xy=(68, 76), xytext=(63, 71),
                arrowprops=dict(arrowstyle="->", color=DEF_COLOR, lw=2.2, linestyle="dashed"))
    ax.text(67, 69, "❌ Chasing ball\n(wrong direction)", color=DEF_COLOR, fontsize=9)

    ax.set_title("Recovery Run Geometry — Goal-Side vs Ball-Side", color="white", fontsize=12, pad=10)
    return fig


def draw_transition_vulnerability():
    fig, ax, _ = _pitch()

    ax.fill_between([62, 120], [0,  0],  [24, 24], color="red", alpha=0.25, zorder=1)
    ax.fill_between([62, 120], [56, 56], [80, 80], color="red", alpha=0.25, zorder=1)
    ax.fill_between([90, 120], [24, 24], [56, 56], color="red", alpha=0.15, zorder=1)

    ax.text(90, 12,  "⚠ Wide flank danger", color="#ff6b6b", fontsize=9, ha="center")
    ax.text(90, 68,  "⚠ Wide flank danger", color="#ff6b6b", fontsize=9, ha="center")
    ax.text(103, 40, "⚠ Central\ndanger",   color="#ff9f40", fontsize=9, ha="center")

    for x, y in [(76, 14), (80, 66), (72, 38)]:
        ax.scatter([x], [y], color=ATK_COLOR, s=200, zorder=5, alpha=0.7)
        ax.annotate("", xy=(x + 9, y), xytext=(x, y),
                    arrowprops=dict(arrowstyle="->", color=ATK_COLOR, lw=1.5))

    ax.text(35, 40, "Attackers caught\nupfield on ball loss",
            color=ATK_COLOR, fontsize=9, ha="center",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#0d3320", alpha=0.75))

    from matplotlib.lines import Line2D
    legend_handles = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor=ATK_COLOR,
               markersize=9, label="Attacker caught upfield", markeredgewidth=0),
        mpatches.Patch(facecolor="red", alpha=0.25, label="Danger zone (wide flank)"),
        mpatches.Patch(facecolor="red", alpha=0.15, label="Danger zone (central)"),
    ]
    ax.legend(handles=legend_handles, loc="lower left", facecolor="#0d3320",
              labelcolor="white", fontsize=8, framealpha=0.9)

    ax.set_title("Transition Vulnerability — Danger Zones After Ball Loss", color="white", fontsize=12, pad=10)
    return fig


# ── Lookup maps ────────────────────────────────────────────────────────────────

DIAGRAM_FUNCTIONS = {
    "Positional Play (Juego de Posición)":  draw_positional_play,
    "Half-Spaces":                          draw_half_spaces,
    "Build-Up Shape Transformations":       draw_build_up_transformation,
    "Cover Shadows":                        draw_cover_shadows,
    "PPDA (Passes Per Defensive Action)":   draw_ppda,
    "Compactness":                          draw_compactness,
    "Defensive Line Height Trade-offs":     draw_defensive_line_height,
    "Man-to-Man vs Zonal Hybrid Systems":   draw_man_marking_zonal,
    "Numbers-Up Exploitation":              draw_numbers_up,
    "xT Gained in Transition":             draw_xt_gained,
    "Recovery Run Geometry":               draw_recovery_run_geometry,
    "Transition Vulnerability Metrics":    draw_transition_vulnerability,
}

YOUTUBE_VIDEOS = {
    "Third-Man Combinations": {
        "id":      "jDTu3U0PcwA",
        "title":   "Chelsea & Third-Man Runs | Possession at High Speed",
        "channel": "Tifo Football",
    },
    "Breaking Compact Blocks": {
        "id":      "0-yqkJjglLM",
        "title":   "How To Beat a Low Block",
        "channel": "Tifo Football",
    },
    "Set Piece Design": {
        "id":      "h747UjOjKwo",
        "title":   "Tactics Explained | West Brom & Set Pieces",
        "channel": "Tifo Football",
    },
    "Press Triggers": {
        "id":      "KMQWMccF83U",
        "title":   "What Are Pressing Traps and Pressing Triggers?",
        "channel": "Tifo Football",
    },
    "Counter-Attack Typology": {
        "id":      "r8rg7QX5Rp8",
        "title":   "Tactics Explained: Tottenham's Counter-Attack",
        "channel": "Tifo Football",
    },
    "The 6-Second Rule": {
        "id":      "lkxXePQul0M",
        "title":   "Gegenpressing vs The 6-Second Rule | Klopp vs Guardiola",
        "channel": "Tifo Football",
    },
    "Carry vs Pass Decision in Transition": {
        "id":      "liPXLR5cfxc",
        "title":   "Pass or Dribble? Unraveling Crucial Decision-Making",
        "channel": "Football Made Simple",
    },
    "Gegenpressing (Counter-Press)": {
        "id":      "oWpPh8zWxEk",
        "title":   "What's Counter-Pressing? Gegenpressing Explained",
        "channel": "Tifo Football",
    },
    "Strategic Fouling": {
        "id":      "rq2guhCgOaI",
        "title":   "Manchester City and the Art of the Tactical Foul",
        "channel": "Tifo Football",
    },
    "Counter-Press vs Drop into Shape": {
        "id":      "RdplXSMOHhc",
        "title":   "What's the Difference Between Pressing and Counter-Pressing?",
        "channel": "Tifo Football",
    },
}


def get_diagram(concept_name: str):
    """Returns a matplotlib Figure for the concept, or None if no diagram exists."""
    fn = DIAGRAM_FUNCTIONS.get(concept_name)
    return fn() if fn else None
