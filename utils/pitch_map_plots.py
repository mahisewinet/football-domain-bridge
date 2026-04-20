"""
Drawing functions for the Pitch Map tab gallery.
Each function returns a matplotlib Figure ready for rendering.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from mplsoccer import Pitch, VerticalPitch

PITCH_COLOR = "#1a4d2b"
LINE_COLOR  = "white"
FIG_BG      = "#0d1f14"
ATK_COLOR   = "#4da6ff"
DEF_COLOR   = "#ff6b6b"
HIGHLIGHT   = "#ffd700"


def _pitch(figsize=(8, 5)):
    p = Pitch(pitch_type="statsbomb", pitch_color=PITCH_COLOR,
              line_color=LINE_COLOR, line_zorder=2)
    fig, ax = p.draw(figsize=figsize)
    fig.patch.set_facecolor(FIG_BG)
    return fig, ax, p


def _vpitch(figsize=(5, 7)):
    p = VerticalPitch(pitch_type="statsbomb", pitch_color=PITCH_COLOR,
                      line_color=LINE_COLOR, line_zorder=2)
    fig, ax = p.draw(figsize=figsize)
    fig.patch.set_facecolor(FIG_BG)
    return fig, ax, p


# ── 1. Pitch Zones Reference Map ──────────────────────────────────────────────

def draw_zones_reference():
    fig, ax, _ = _pitch()

    # Thirds
    thirds = [
        (0,   40, "#ff6b6b", 0.10, "DEFENSIVE\nTHIRD"),
        (40,  80, "#ffd700", 0.10, "MIDDLE\nTHIRD"),
        (80, 120, "#5dbb7f", 0.10, "ATTACKING\nTHIRD"),
    ]
    for x0, x1, color, alpha, label in thirds:
        ax.fill_between([x0, x1], [0, 0], [80, 80], color=color, alpha=alpha, zorder=1)
        ax.text((x0 + x1) / 2, 74, label, color=color, fontsize=8,
                ha="center", va="center", fontweight="bold")

    # Half-spaces
    for y0, y1 in [(16, 32), (48, 64)]:
        ax.fill_between([0, 120], [y0, y0], [y1, y1],
                        color=HIGHLIGHT, alpha=0.14, zorder=2)

    ax.text(60, 24, "Half-Space", color=HIGHLIGHT, fontsize=8, ha="center",
            va="center", style="italic")
    ax.text(60, 56, "Half-Space", color=HIGHLIGHT, fontsize=8, ha="center",
            va="center", style="italic")

    # Vertical corridor labels — x=20 keeps them clear of the goal frame
    corridors = [(8, "Left Wide"), (24, "L Half-Space"), (40, "Central"),
                 (56, "R Half-Space"), (72, "Right Wide")]
    for y, label in corridors:
        ax.text(20, y, label, color="white", fontsize=6.5, ha="left", va="center",
                alpha=0.7, rotation=90)

    # Penalty areas already drawn by mplsoccer
    ax.text(108, 40, "Box", color="white", fontsize=8, ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#0d3320", alpha=0.8))
    ax.text(12,  40, "Box", color="white", fontsize=8, ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#0d3320", alpha=0.8))

    legend_handles = [
        mpatches.Patch(facecolor="#ff6b6b", alpha=0.5, label="Defensive third"),
        mpatches.Patch(facecolor="#ffd700", alpha=0.5, label="Middle third"),
        mpatches.Patch(facecolor="#5dbb7f", alpha=0.5, label="Attacking third"),
        mpatches.Patch(facecolor=HIGHLIGHT, alpha=0.3, label="Half-space"),
    ]
    ax.legend(handles=legend_handles, loc="lower right", facecolor="#0d3320",
              labelcolor="white", fontsize=8, framealpha=0.9)

    ax.set_title("Pitch Zone Reference Map", color="white", fontsize=12, pad=10)
    return fig


# ── 2. xG Shot Map ────────────────────────────────────────────────────────────

def draw_shot_map():
    fig, ax, _ = _pitch()

    shots = [
        (108, 40, 0.76, True,  "Header"),
        (90,  35, 0.15, False, "Left foot"),
        (95,  55, 0.08, False, "Right foot"),
        (105, 38, 0.45, True,  "Right foot"),
        (82,  42, 0.04, False, "Right foot"),
        (103, 62, 0.12, False, "Right foot"),
        (110, 44, 0.65, True,  "Left foot"),
        (88,  30, 0.06, False, "Header"),
        (100, 48, 0.28, False, "Right foot"),
        (112, 36, 0.82, True,  "Right foot"),
        (97,  20, 0.09, False, "Right foot"),
        (107, 58, 0.33, True,  "Header"),
        (85,  50, 0.05, False, "Left foot"),
        (115, 42, 0.71, False, "Right foot"),
    ]

    for x, y, xg, is_goal, _ in shots:
        color = ATK_COLOR if is_goal else "white"
        ax.scatter([x], [y], color=color, s=xg * 2000, alpha=0.78,
                   edgecolors="white", linewidth=1.4, zorder=5)

    total_xg = sum(s[2] for s in shots)
    goals    = sum(1 for s in shots if s[3])

    ax.scatter([], [], color=ATK_COLOR, s=200, label="Goal", edgecolors="white", lw=1.4)
    ax.scatter([], [], color="white",    s=200, label="No Goal", edgecolors="white", lw=1.4)
    ax.legend(loc="lower left", facecolor="#0d3320", labelcolor="white", fontsize=9)

    ax.text(85, 73,
            f"Shots: {len(shots)}  |  Goals: {goals}  |  Total xG: {total_xg:.2f}",
            color="white", fontsize=9, ha="center",
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#0d3320", alpha=0.85))
    ax.text(85, 5, "Circle size ∝ xG value", color="white", fontsize=8, ha="center", alpha=0.7)
    ax.set_title("xG Shot Map — Shot Locations & Quality", color="white", fontsize=12, pad=10)
    return fig


# ── 3. Defensive Mid-Block ────────────────────────────────────────────────────

def draw_defensive_midblock():
    fig, ax, _ = _pitch()

    # 4-4-2 mid-block (defending team, right side)
    def_xs = [18, 42, 42, 42, 42, 55, 55, 55, 55, 65, 65]
    def_ys = [40, 12, 30, 50, 68, 15, 30, 50, 65, 28, 52]
    ax.scatter(def_xs, def_ys, color=DEF_COLOR, s=230, zorder=5,
               edgecolors="white", lw=1.2)

    # Bounding box showing block shape
    x_min, x_max = min(def_xs[1:]) - 4, max(def_xs) + 4
    y_min, y_max = 8, 72
    ax.add_patch(mpatches.Rectangle(
        (x_min, y_min), x_max - x_min, y_max - y_min,
        lw=1.5, edgecolor=HIGHLIGHT, facecolor="none", linestyle="--", zorder=3,
    ))

    # Attacking team — full 4-3-3 pushing into the block
    # GK stays deep, 4 defenders, 3 midfielders, 3 forwards
    atk_players = [
        (105, 40),                          # GK
        (95, 12), (95, 30), (95, 50), (95, 68),  # back 4
        (82, 22), (80, 40), (82, 58),       # midfield 3
        (72, 12), (70, 40), (72, 65),       # front 3
    ]
    ball_carrier = (80, 40)  # central midfielder on the ball

    for x, y in atk_players:
        ax.scatter([x], [y], color=ATK_COLOR, s=200, zorder=5,
                   edgecolors="white", lw=1.2)

    # Ball carrier — same color but with a black dot on top to mark possession
    ax.scatter([ball_carrier[0]], [ball_carrier[1]], color=ATK_COLOR, s=200,
               zorder=6, edgecolors="white", lw=1.2)
    ax.scatter([ball_carrier[0]], [ball_carrier[1]], color="black", s=45, zorder=7)

    # PPDA zone label
    ax.fill_between([60, 120], [0, 0], [80, 80], color=ATK_COLOR, alpha=0.06, zorder=1)
    ax.text(90, 73, "PPDA counting zone", color=ATK_COLOR, fontsize=8,
            ha="center", alpha=0.85)

    ax.text(28, 8,
            "4-4-2\nMid-Block",
            color=DEF_COLOR, fontsize=9, ha="center", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#0d3320", alpha=0.8))

    # Legend
    ax.scatter([], [], color=DEF_COLOR, s=160, edgecolors="white", lw=1.2,
               label="Defending team (4-4-2)")
    ax.scatter([], [], color=ATK_COLOR, s=160, edgecolors="white", lw=1.2,
               label="Attacking team (4-3-3)")
    # Ball carrier legend — two stacked markers drawn as a custom handle via proxy
    from matplotlib.lines import Line2D
    ball_handle = Line2D([0], [0], marker="o", color="w", markerfacecolor=ATK_COLOR,
                         markersize=10, label="Ball carrier",
                         markeredgecolor="white", markeredgewidth=1.2)
    dot_handle  = Line2D([0], [0], marker="o", color="w", markerfacecolor="black",
                         markersize=5, label="  ● = has ball", markeredgewidth=0)
    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles=handles + [ball_handle, dot_handle],
              loc="lower right", facecolor="#0d3320", labelcolor="white",
              fontsize=8, framealpha=0.9)

    ax.set_title("Defensive Mid-Block Shape (4-4-2 vs 4-3-3)", color="white", fontsize=12, pad=10)
    return fig


# ── 4. Pass Network ───────────────────────────────────────────────────────────

def draw_pass_network():
    fig, ax, _ = _pitch()

    players = {
        "GK":  (8,  40),
        "RB":  (28, 12),
        "CB1": (28, 30),
        "CB2": (28, 50),
        "LB":  (28, 68),
        "DM":  (48, 40),
        "CM1": (62, 25),
        "CM2": (62, 55),
        "RW":  (82, 10),
        "CF":  (88, 40),
        "LW":  (82, 70),
    }
    touches = {"GK": 45, "RB": 62, "CB1": 80, "CB2": 78, "LB": 60,
               "DM": 95, "CM1": 70, "CM2": 68, "RW": 55, "CF": 50, "LW": 52}

    edges = [
        ("GK",  "CB1", 32), ("GK",  "CB2", 28),
        ("CB1", "DM",  45), ("CB2", "DM",  40),
        ("CB1", "CB2", 22), ("RB",  "DM",  18),
        ("LB",  "DM",  16), ("DM",  "CM1", 38),
        ("DM",  "CM2", 35), ("CM1", "RW",  20),
        ("CM2", "LW",  18), ("CM1", "CF",  15),
        ("DM",  "CF",  12),
    ]

    for p1, p2, count in edges:
        x1, y1 = players[p1]
        x2, y2 = players[p2]
        ax.plot([x1, x2], [y1, y2], color="white",
                lw=count / 11, alpha=0.45, zorder=3)

    for name, (x, y) in players.items():
        size = touches[name] * 2.5
        ax.scatter([x], [y], color=ATK_COLOR, s=size,
                   edgecolors="white", lw=1.5, zorder=5)
        ax.text(x, y - 5, name, color="white", fontsize=7,
                ha="center", va="top")

    from matplotlib.lines import Line2D
    legend_handles = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor=ATK_COLOR,
               markersize=11, label="Player (size = touches)", markeredgecolor="white", markeredgewidth=1.5),
        Line2D([0], [0], color="white", lw=3.5, alpha=0.45, label="High pass volume"),
        Line2D([0], [0], color="white", lw=1.0, alpha=0.45, label="Low pass volume"),
    ]
    ax.legend(handles=legend_handles, loc="lower left", facecolor="#0d3320",
              labelcolor="white", fontsize=8, framealpha=0.9)

    ax.set_title("Pass Network — Team Shape & Key Relationships", color="white", fontsize=12, pad=10)
    return fig


# ── 5. Player Touch Heatmap ───────────────────────────────────────────────────

def draw_touch_heatmap():
    fig, ax, pitch = _pitch()

    rng = np.random.default_rng(7)
    x = np.concatenate([
        rng.normal(80, 10, 80),
        rng.normal(60, 8,  40),
        rng.normal(95, 6,  30),
    ])
    y = np.concatenate([
        rng.normal(20, 8,  80),
        rng.normal(35, 10, 40),
        rng.normal(15, 6,  30),
    ])
    x = np.clip(x, 0, 120)
    y = np.clip(y, 0, 80)

    pitch.kdeplot(x, y, ax=ax, fill=True, cmap="YlOrRd",
                  levels=80, alpha=0.75, zorder=2, bw_adjust=0.7)

    ax.text(80, 73, "Right Winger — 90-min touch map", color="white",
            fontsize=9, ha="center",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#0d3320", alpha=0.8))

    legend_handles = [
        mpatches.Patch(facecolor="#ffff00", alpha=0.8, label="Low touch density"),
        mpatches.Patch(facecolor="#ff6600", alpha=0.8, label="Medium touch density"),
        mpatches.Patch(facecolor="#cc0000", alpha=0.8, label="High touch density"),
    ]
    ax.legend(handles=legend_handles, loc="lower left", facecolor="#0d3320",
              labelcolor="white", fontsize=8, framealpha=0.9)

    ax.set_title("Player Touch Heatmap — Activity Zones", color="white", fontsize=12, pad=10)
    return fig


# ── 6. Set Piece Delivery Zones (Corner) ──────────────────────────────────────

def draw_set_piece_zones():
    fig, ax, _ = _pitch()

    # Delivery zones from left corner (x=0, y=0 corner)
    zones = [
        # (x0, y0, w, h, color, alpha, label)
        (102, 30, 14, 20, "#5dbb7f", 0.30, "Near\nPost"),
        (90,  30, 12, 20, ATK_COLOR, 0.22, "Penalty\nSpot"),
        (102, 50, 14, 18, "#ff9f40", 0.28, "Far\nPost"),
        (80,  55, 14, 16, DEF_COLOR, 0.18, "Edge\nof Box"),
    ]
    for x0, y0, w, h, color, alpha, label in zones:
        ax.add_patch(mpatches.Rectangle(
            (x0, y0), w, h, facecolor=color, alpha=alpha, zorder=2,
            edgecolor="white", lw=1, linestyle="--"
        ))
        ax.text(x0 + w / 2, y0 + h / 2, label, color="white", fontsize=8,
                ha="center", va="center", fontweight="bold", zorder=4)

    # Corner flag position
    ax.scatter([0], [0], color=HIGHLIGHT, s=200, zorder=6, marker="*")
    ax.text(4, 4, "Corner", color=HIGHLIGHT, fontsize=8)

    # Delivery arc
    theta = np.linspace(0, np.pi / 3, 40)
    r = 70
    cx, cy = 0, 0
    arc_x = cx + r * np.cos(theta) * 0.9
    arc_y = cy + r * np.sin(theta) * 0.65
    ax.plot(arc_x, arc_y, color=HIGHLIGHT, lw=1.5, linestyle="dashed",
            alpha=0.6, zorder=3)

    # Defenders in wall
    wall_ys = [32, 38, 44, 50, 56]
    for wy in wall_ys:
        ax.scatter([104], [wy], color=DEF_COLOR, s=160, zorder=5,
                   edgecolors="white", lw=1)
    from matplotlib.lines import Line2D
    legend_handles = [
        Line2D([0], [0], marker="*", color="w", markerfacecolor=HIGHLIGHT,
               markersize=11, label="Corner kick position", markeredgewidth=0),
        Line2D([0], [0], color=HIGHLIGHT, lw=1.5, linestyle="--", label="Delivery arc"),
        mpatches.Patch(facecolor="#5dbb7f", alpha=0.5, label="Near post zone"),
        mpatches.Patch(facecolor=ATK_COLOR, alpha=0.4, label="Penalty spot zone"),
        mpatches.Patch(facecolor="#ff9f40", alpha=0.5, label="Far post zone"),
        mpatches.Patch(facecolor=DEF_COLOR, alpha=0.35, label="Edge of box zone"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=DEF_COLOR,
               markersize=8, label="Defending players", markeredgecolor="white", markeredgewidth=1),
    ]
    ax.legend(handles=legend_handles, loc="lower left", facecolor="#0d3320",
              labelcolor="white", fontsize=7.5, framealpha=0.9, ncol=2)

    ax.set_title("Set Piece Delivery Zones — Corner Kick", color="white", fontsize=12, pad=10)
    return fig


# ── 7. Counter-Attack Sequence ────────────────────────────────────────────────

def draw_counter_attack():
    fig, ax, _ = _pitch()

    # Ball recovery point
    ax.scatter([38], [52], color=HIGHLIGHT, s=260, zorder=7, marker="*")
    ax.text(38, 57, "Ball\nrecovered", color=HIGHLIGHT, fontsize=8,
            ha="center", fontweight="bold")

    # 3 phases of counter-attack with arrows
    sequence = [
        (38, 52, 58, 45, ATK_COLOR, "1. Carry\n(6 sec)"),
        (58, 45, 82, 38, ATK_COLOR, "2. Pass\n(wide)"),
        (82, 38, 108, 36, ATK_COLOR, "3. Cross\n→ shot"),
    ]
    for x0, y0, x1, y1, color, label in sequence:
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                    arrowprops=dict(arrowstyle="-|>", color=color,
                                   lw=2.5, mutation_scale=16))
        ax.scatter([x0], [y0], color=color, s=180, zorder=6,
                   edgecolors="white", lw=1.2)
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + 5
        ax.text(mx, my, label, color=color, fontsize=8, ha="center",
                bbox=dict(boxstyle="round,pad=0.2", facecolor="#0d3320", alpha=0.75))

    ax.scatter([108], [36], color=ATK_COLOR, s=180, zorder=6,
               edgecolors="white", lw=1.2)

    # Disorganised defenders caught high
    for dx, dy in [(65, 60), (72, 55), (80, 62), (90, 58)]:
        ax.scatter([dx], [dy], color=DEF_COLOR, s=160, zorder=5,
                   edgecolors="white", lw=1, alpha=0.6)
        ax.annotate("", xy=(dx, dy - 10), xytext=(dx, dy),
                    arrowprops=dict(arrowstyle="->", color=DEF_COLOR,
                                   lw=1.2, alpha=0.5))

    from matplotlib.lines import Line2D
    legend_handles = [
        Line2D([0], [0], marker="*", color="w", markerfacecolor=HIGHLIGHT,
               markersize=11, label="Ball recovery point", markeredgewidth=0),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=ATK_COLOR,
               markersize=9,  label="Attacking player", markeredgecolor="white", markeredgewidth=1.2),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=DEF_COLOR,
               markersize=9,  label="Defender (scrambling back)", markeredgecolor="white", markeredgewidth=1.2),
        Line2D([0], [0], color=ATK_COLOR, lw=2.5, label="Attack phase (carry / pass / cross)"),
    ]
    ax.legend(handles=legend_handles, loc="lower left", facecolor="#0d3320",
              labelcolor="white", fontsize=8, framealpha=0.9)

    ax.set_title("Counter-Attack Sequence — 3-Phase Direct Break", color="white", fontsize=12, pad=10)
    return fig


# ── Plot registry ─────────────────────────────────────────────────────────────

PITCH_MAP_PLOTS = [
    {
        "title": "Pitch Zone Reference Map",
        "draw":  draw_zones_reference,
        "explanation": (
            "**What it shows:** The pitch divided into its standard analytical zones — "
            "defensive, middle, and attacking thirds along the horizontal axis, and five "
            "vertical corridors (left wide, left half-space, central, right half-space, "
            "right wide) across the width.\n\n"
            "**Why it matters:** Most football data models assign spatial context using these "
            "zones. An AI agent querying StatsBomb data will constantly reference 'final third', "
            "'half-space', or 'penalty area' events. This map is the spatial vocabulary "
            "underlying nearly every football metric."
        ),
    },
    {
        "title": "xG Shot Map",
        "draw":  draw_shot_map,
        "explanation": (
            "**What it shows:** Every shot in a match plotted on the pitch. Circle size is "
            "proportional to the xG value of the shot — bigger = higher quality chance. "
            "Blue = goal scored, white = no goal.\n\n"
            "**Why it matters:** The shot map is one of the most common outputs in football "
            "analytics. Comparing actual goals vs total xG tells you whether a team got "
            "lucky (scored more than xG) or unlucky (scored less). An AI agent can use "
            "this to flag shot quality vs shot volume patterns."
        ),
    },
    {
        "title": "Defensive Mid-Block (4-4-2)",
        "draw":  draw_defensive_midblock,
        "explanation": (
            "**What it shows:** A 4-4-2 defensive block positioned in the middle third. "
            "The dashed yellow rectangle is the team's defensive 'bounding box' — a measure "
            "of compactness. The shaded right half is the PPDA counting zone, where passes "
            "allowed vs defensive actions are tracked.\n\n"
            "**Why it matters:** Understanding defensive shape helps an AI agent classify "
            "a team's style from event data. A compact bounding box + high PPDA = low block. "
            "A wide box with low PPDA = aggressive high press."
        ),
    },
    {
        "title": "Pass Network",
        "draw":  draw_pass_network,
        "explanation": (
            "**What it shows:** Each player is a node — size represents total touches. "
            "Edges between nodes represent passing connections, with thickness "
            "proportional to the number of passes between those two players.\n\n"
            "**Why it matters:** Pass networks reveal a team's structural shape and who "
            "the key connectors are. A dominant DM node = pivot-heavy build-up. "
            "Thin edges between forwards and midfielders = isolated attack. "
            "An AI agent can use pass network centrality metrics (e.g. betweenness) "
            "to detect how a team is building possession."
        ),
    },
    {
        "title": "Player Touch Heatmap",
        "draw":  draw_touch_heatmap,
        "explanation": (
            "**What it shows:** A kernel density estimate (KDE) of all touches by a "
            "right winger across 90 minutes. Hotter colours = higher touch concentration.\n\n"
            "**Why it matters:** Heatmaps reveal a player's role and positional tendencies. "
            "A right winger who is hot in the wide channel vs one who drifts centrally "
            "tells very different tactical stories. In event data, this is derived from "
            "all ball-receipt, carry, dribble, and shot events for a player."
        ),
    },
    {
        "title": "Set Piece Delivery Zones (Corner)",
        "draw":  draw_set_piece_zones,
        "explanation": (
            "**What it shows:** The four main delivery target zones for a corner kick — "
            "near post, penalty spot, far post, and edge of the box. The dashed arc "
            "represents a typical in-swinging delivery trajectory.\n\n"
            "**Why it matters:** Set pieces account for roughly 30% of goals in top "
            "football, making them a major analytics domain. An AI agent can analyse "
            "StatsBomb shot freeze-frame data to classify corner routines and identify "
            "which delivery zones a team targets most."
        ),
    },
    {
        "title": "Counter-Attack Sequence",
        "draw":  draw_counter_attack,
        "explanation": (
            "**What it shows:** A three-phase direct counter-attack — ball recovery in "
            "the defensive half, a forward carry, a wide pass, then a cross into the box. "
            "Defenders (red) are shown scrambling back, caught high.\n\n"
            "**Why it matters:** Counters are identified in event data by tracking "
            "sequences where a team gains possession and reaches the final third within "
            "a set number of passes and seconds (typically ≤3 passes, ≤15 seconds). "
            "The Expected Threat (xT) gained along the carry/pass chain is a key metric "
            "for measuring counter-attack danger."
        ),
    },
]
