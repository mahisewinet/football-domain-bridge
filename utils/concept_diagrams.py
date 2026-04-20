"""
Diagram drawing functions for the Concept Library tab.
Each function returns a matplotlib Figure ready for st.pyplot().
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from mplsoccer import Pitch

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


# ── Core Metrics ──────────────────────────────────────────────────────────────

def draw_xg_shotmap():
    fig, ax, _ = _pitch()
    shots = [
        (108, 40, 0.76, True),
        (90,  35, 0.15, False),
        (95,  55, 0.08, False),
        (105, 38, 0.45, True),
        (82,  42, 0.04, False),
        (103, 60, 0.12, False),
        (110, 44, 0.65, True),
        (88,  30, 0.06, False),
        (100, 48, 0.28, False),
        (112, 36, 0.82, True),
    ]
    for x, y, xg, is_goal in shots:
        color = ATK_COLOR if is_goal else "white"
        ax.scatter([x], [y], color=color, s=xg * 2200, alpha=0.75,
                   edgecolors="white", linewidth=1.5, zorder=5)

    ax.scatter([], [], color=ATK_COLOR, s=200, label="Goal",
               edgecolors="white", linewidth=1.5)
    ax.scatter([], [], color="white",    s=200, label="No Goal",
               edgecolors="white", linewidth=1.5)
    ax.legend(loc="lower left", facecolor="#0d3320", labelcolor="white", fontsize=9)
    ax.text(90, 72, "Circle size ∝ xG value", color="white", fontsize=9, ha="center")
    ax.set_title("xG Shot Map — Shot Quality by Location", color="white", fontsize=12, pad=10)
    return fig


def draw_psxg_goalframe():
    fig, ax = plt.subplots(figsize=(8, 5))
    fig.patch.set_facecolor(FIG_BG)
    ax.set_facecolor("#0d3320")
    ax.set_xlim(-0.5, 7.82)
    ax.set_ylim(-1.2, 3.2)
    ax.axis("off")

    # Goal frame with crossbar shading
    ax.add_patch(mpatches.Rectangle((0, 0), 7.32, 2.44, lw=4,
                                    edgecolor="white", facecolor="#1a4d2b", zorder=2))

    # 6 goal zones — (x0, y0, width, height, psxg, top_label, bottom_label)
    zones = [
        (0,    1.22, 2.44, 1.22, 0.38, "Bottom Left",  "PSxG 0.38"),
        (2.44, 1.22, 2.44, 1.22, 0.22, "Bottom Centre","PSxG 0.22"),
        (4.88, 1.22, 2.44, 1.22, 0.38, "Bottom Right", "PSxG 0.38"),
        (0,    0,    2.44, 1.22, 0.65, "Top Left",     "PSxG 0.65"),
        (2.44, 0,    2.44, 1.22, 0.55, "Top Centre",   "PSxG 0.55"),
        (4.88, 0,    2.44, 1.22, 0.65, "Top Right",    "PSxG 0.65"),
    ]
    cmap = plt.cm.RdYlGn
    for x0, y0, w, h, psxg, zone_name, psxg_label in zones:
        color = cmap(psxg)
        ax.add_patch(mpatches.Rectangle((x0, y0), w, h,
                                        facecolor=color, alpha=0.80, zorder=3,
                                        edgecolor="white", lw=1.5))
        cx, cy = x0 + w / 2, y0 + h / 2
        ax.text(cx, cy + 0.22, zone_name, color="white", fontsize=10,
                ha="center", va="center", fontweight="bold", zorder=6)
        ax.text(cx, cy - 0.18, psxg_label, color="white", fontsize=11,
                ha="center", va="center", fontweight="bold", zorder=6,
                bbox=dict(boxstyle="round,pad=0.15", facecolor="#00000055", lw=0))

    # Colour scale legend
    for val, label in [(0.22, "Low (0.22)"), (0.55, "Mid (0.55)"), (0.65, "High (0.65)")]:
        pass
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(0, 1))
    sm.set_array([])
    cbar = fig.colorbar(sm, ax=ax, orientation="horizontal",
                        fraction=0.04, pad=0.01, aspect=30)
    cbar.set_label("PSxG difficulty (0 = easy save → 1 = certain goal)", color="white", fontsize=9)
    cbar.ax.tick_params(colors="white", labelsize=8)

    ax.set_title("Post-Shot xG (PSxG) — Save Difficulty by Goal Zone",
                 color="white", fontsize=13, pad=14, fontweight="bold")
    ax.text(3.66, -0.85,
            "Higher PSxG = harder save for the goalkeeper",
            color="#aaaaaa", fontsize=9, ha="center", style="italic")
    plt.tight_layout()
    return fig


# ── Ball Progression ──────────────────────────────────────────────────────────

def draw_progressive_passes():
    fig, ax, _ = _pitch()
    passes = [
        (35, 25, 75, 18, True),
        (42, 55, 80, 65, True),
        (28, 40, 65, 38, True),
        (60, 30, 95, 22, True),
        (55, 50, 88, 58, True),
        (38, 35, 48, 32, False),
        (50, 60, 62, 55, False),
        (30, 42, 45, 44, False),
    ]
    for x0, y0, x1, y1, progressive in passes:
        color = "#5dbb7f" if progressive else "#888888"
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                    arrowprops=dict(arrowstyle="->", color=color,
                                   lw=2.0 if progressive else 1.0))
        ax.scatter([x0], [y0], color=color, s=60, zorder=5)

    ax.plot([], [], color="#5dbb7f", lw=2, label="Progressive pass")
    ax.plot([], [], color="#888888", lw=1, label="Non-progressive pass")
    ax.legend(loc="lower left", facecolor="#0d3320", labelcolor="white", fontsize=9)
    ax.set_title("Progressive Passes — Advancing Toward Goal", color="white", fontsize=12, pad=10)
    return fig


def draw_progressive_carries():
    fig, ax, _ = _pitch()
    carries = [
        (55, 20, 80, 15, True),
        (62, 45, 88, 40, True),
        (70, 62, 95, 58, True),
        (45, 35, 68, 30, True),
        (38, 55, 52, 52, False),
        (60, 70, 72, 68, False),
    ]
    for x0, y0, x1, y1, progressive in carries:
        color = HIGHLIGHT if progressive else "#888888"
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                    arrowprops=dict(arrowstyle="-|>", color=color,
                                   lw=2.2 if progressive else 1.0,
                                   mutation_scale=15))
        ax.scatter([x0], [y0], color=color, s=80, zorder=5)

    ax.plot([], [], color=HIGHLIGHT,   lw=2.2, label="Progressive carry")
    ax.plot([], [], color="#888888", lw=1.0, label="Non-progressive carry")
    ax.legend(loc="lower left", facecolor="#0d3320", labelcolor="white", fontsize=9)
    ax.set_title("Progressive Carries — Ball Advancement by Dribble", color="white", fontsize=12, pad=10)
    return fig


def draw_field_tilt():
    fig, ax, _ = _pitch()

    # Colour the 3 thirds
    thirds = [
        (0,   40, "#ff6b6b", 0.12, "Defensive\nThird"),
        (40,  80, "#ffd700", 0.12, "Middle\nThird"),
        (80, 120, "#5dbb7f", 0.25, "Attacking\nThird"),
    ]
    for x0, x1, color, alpha, label in thirds:
        ax.fill_between([x0, x1], [0, 0], [80, 80], color=color, alpha=alpha, zorder=1)

    # Field tilt % labels
    ax.text(20, 40, "Home: 14%\nAway: 86%", color="white", fontsize=10,
            ha="center", va="center",
            bbox=dict(boxstyle="round", facecolor="#0d3320", alpha=0.7))
    ax.text(60, 40, "Home: 48%\nAway: 52%", color="white", fontsize=10,
            ha="center", va="center",
            bbox=dict(boxstyle="round", facecolor="#0d3320", alpha=0.7))
    ax.text(100, 40, "Home: 78%\nAway: 22%", color=HIGHLIGHT, fontsize=11,
            ha="center", va="center", fontweight="bold",
            bbox=dict(boxstyle="round", facecolor="#0d3320", alpha=0.8))

    ax.text(100, 73, "Field Tilt = 78%", color=HIGHLIGHT,
            fontsize=10, ha="center", fontweight="bold")

    legend_handles = [
        mpatches.Patch(facecolor="#ff6b6b", alpha=0.5, label="Defensive third"),
        mpatches.Patch(facecolor="#ffd700", alpha=0.5, label="Middle third"),
        mpatches.Patch(facecolor="#5dbb7f", alpha=0.5, label="Attacking third"),
    ]
    ax.legend(handles=legend_handles, loc="lower left", facecolor="#0d3320",
              labelcolor="white", fontsize=8, framealpha=0.9)

    ax.set_title("Field Tilt — Final Third Touch Dominance", color="white", fontsize=12, pad=10)
    return fig


# ── Spatial Analytics ─────────────────────────────────────────────────────────

def draw_voronoi():
    fig, ax, pitch = _pitch()

    rng = np.random.default_rng(42)
    x_home = np.array([10, 25, 25, 25, 25, 45, 50, 55, 70, 80, 85])
    y_home = np.array([40, 15, 30, 50, 65, 25, 40, 55, 20, 10, 40])
    x_away = np.array([110, 95, 95, 95, 95, 75, 70, 65, 50, 40, 35])
    y_away = np.array([40, 15, 30, 50, 65, 25, 40, 55, 70, 60, 40])

    x_all   = np.concatenate([x_home, x_away])
    y_all   = np.concatenate([y_home, y_away])
    teams   = np.concatenate([np.zeros(len(x_home)), np.ones(len(x_away))])

    try:
        team1, team2 = pitch.voronoi(x_all, y_all, teams)
        pitch.polygon(team1, ax=ax, fc=ATK_COLOR, alpha=0.22, ec="white", lw=0.5)
        pitch.polygon(team2, ax=ax, fc=DEF_COLOR, alpha=0.22, ec="white", lw=0.5)
    except Exception:
        pass

    ax.scatter(x_home, y_home, color=ATK_COLOR, s=180, zorder=5, edgecolors="white", lw=1)
    ax.scatter(x_away, y_away, color=DEF_COLOR,  s=180, zorder=5, edgecolors="white", lw=1)

    ax.scatter([], [], color=ATK_COLOR, s=120, label="Home")
    ax.scatter([], [], color=DEF_COLOR,  s=120, label="Away")
    ax.legend(loc="lower center", facecolor="#0d3320", labelcolor="white",
              fontsize=9, ncol=2)
    ax.set_title("Voronoi Diagram — Space Control per Player", color="white", fontsize=12, pad=10)
    return fig


def draw_heatmap():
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
    ax.set_title("Heat Map — Player Touch Density (Right Winger)", color="white", fontsize=12, pad=10)
    return fig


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
    touches = {"GK":45, "RB":62, "CB1":80, "CB2":78, "LB":60,
               "DM":95, "CM1":70, "CM2":68, "RW":55, "CF":50, "LW":52}

    edges = [
        ("GK", "CB1", 32), ("GK", "CB2", 28),
        ("CB1","DM",  45), ("CB2","DM",  40),
        ("CB1","CB2", 22), ("RB", "DM",  18),
        ("LB", "DM",  16), ("DM", "CM1", 38),
        ("DM", "CM2", 35), ("CM1","RW",  20),
        ("CM2","LW",  18), ("CM1","CF",  15),
        ("DM", "CF",  12),
    ]

    for p1, p2, count in edges:
        x1, y1 = players[p1]
        x2, y2 = players[p2]
        ax.plot([x1, x2], [y1, y2], color="white",
                lw=count / 12, alpha=0.5, zorder=3)

    for name, (x, y) in players.items():
        size = touches[name] * 2.5
        ax.scatter([x], [y], color=ATK_COLOR, s=size,
                   edgecolors="white", lw=1.5, zorder=5)
        ax.text(x, y - 5, name, color="white", fontsize=7,
                ha="center", va="top")

    from matplotlib.lines import Line2D
    legend_handles = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor=ATK_COLOR,
               markersize=11, label="Player (size = touches)", markeredgecolor="white", markeredgewidth=1),
        Line2D([0], [0], color="white", lw=3, alpha=0.5, label="High pass volume"),
        Line2D([0], [0], color="white", lw=1, alpha=0.5, label="Low pass volume"),
    ]
    ax.legend(handles=legend_handles, loc="lower left", facecolor="#0d3320",
              labelcolor="white", fontsize=8, framealpha=0.9)

    ax.set_title("Pass Network — Team Shape & Key Passing Relationships", color="white", fontsize=12, pad=10)
    return fig


# ── Player Evaluation ─────────────────────────────────────────────────────────

def draw_radar_chart():
    labels = ["xG / 90", "xA / 90", "Prog.\nPasses", "Prog.\nCarries",
              "Press\nActions", "Dribbles\nWon", "Aerial\nWon"]
    values = [72, 85, 90, 78, 65, 55, 30]
    n = len(labels)
    angles = np.linspace(0, 2 * np.pi, n, endpoint=False).tolist()
    angles += angles[:1]
    values_plot = values + values[:1]

    fig, ax = plt.subplots(figsize=(5.5, 5.5), subplot_kw=dict(polar=True))
    fig.patch.set_facecolor(FIG_BG)
    ax.set_facecolor("#0d1f14")

    ax.plot(angles, values_plot, color=ATK_COLOR, lw=2, zorder=4)
    ax.fill(angles, values_plot, color=ATK_COLOR, alpha=0.3, zorder=3)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels, color="white", fontsize=9)
    ax.set_yticks([20, 40, 60, 80, 100])
    ax.set_yticklabels(["20", "40", "60", "80", "100"],
                       color="grey", fontsize=7)
    ax.set_ylim(0, 100)
    ax.spines["polar"].set_color("grey")
    ax.grid(color="grey", alpha=0.3)

    ax.set_title("Radar Chart — Attacking Midfielder Profile (Percentile Ranks)",
                 color="white", fontsize=11, pad=20)
    plt.tight_layout()
    return fig


def draw_percentile_bars():
    metrics = ["xG / 90", "xA / 90", "Progressive Passes",
               "Progressive Carries", "Pressing Actions",
               "Ball Recoveries", "Aerial Duels Won"]
    percentiles = [88, 91, 85, 78, 62, 55, 30]
    colors = ["#5dbb7f" if p >= 70 else "#ffd700" if p >= 40 else "#ff6b6b"
              for p in percentiles]

    fig, ax = plt.subplots(figsize=(7, 4))
    fig.patch.set_facecolor(FIG_BG)
    ax.set_facecolor(FIG_BG)

    bars = ax.barh(metrics, percentiles, color=colors, height=0.55,
                   edgecolor="none", zorder=3)
    ax.axvline(x=50, color="white", lw=1, linestyle="--", alpha=0.4, zorder=4)

    for bar, pct in zip(bars, percentiles):
        ax.text(bar.get_width() + 1.5, bar.get_y() + bar.get_height() / 2,
                f"{pct}th", va="center", color="white", fontsize=9)

    ax.set_xlim(0, 108)
    ax.set_xlabel("Percentile rank within position cohort", color="white", fontsize=9)
    ax.tick_params(colors="white")
    ax.spines[:].set_visible(False)
    ax.set_title("Z-Scores & Percentile Ranks — Player Profile", color="white", fontsize=12, pad=10)
    for label in ax.get_yticklabels():
        label.set_color("white")

    legend_handles = [
        mpatches.Patch(facecolor="#5dbb7f", label="Top performer  (≥ 70th percentile)"),
        mpatches.Patch(facecolor="#ffd700", label="Average  (40–69th percentile)"),
        mpatches.Patch(facecolor="#ff6b6b", label="Below average  (< 40th percentile)"),
    ]
    ax.legend(handles=legend_handles, loc="lower right", facecolor="#0d3320",
              labelcolor="white", fontsize=8, framealpha=0.9)

    plt.tight_layout()
    return fig


# ── Defensive Analytics ───────────────────────────────────────────────────────

def draw_ball_recoveries():
    fig, ax, _ = _pitch()

    rng = np.random.default_rng(21)
    rec_own   = np.column_stack([rng.uniform(0,  40, 25), rng.uniform(0, 80, 25)])
    rec_mid   = np.column_stack([rng.uniform(40, 80, 30), rng.uniform(0, 80, 30)])
    rec_att   = np.column_stack([rng.uniform(80,120, 20), rng.uniform(0, 80, 20)])

    ax.scatter(rec_own[:, 0], rec_own[:, 1], color=DEF_COLOR,
               s=60, alpha=0.6, zorder=5, label="Own third")
    ax.scatter(rec_mid[:, 0], rec_mid[:, 1], color=HIGHLIGHT,
               s=60, alpha=0.6, zorder=5, label="Middle third")
    ax.scatter(rec_att[:, 0], rec_att[:, 1], color="#5dbb7f",
               s=60, alpha=0.8, zorder=5, label="Attacking third (High)")

    for x in [40, 80]:
        ax.plot([x, x], [0, 80], color="white", lw=1, alpha=0.35, linestyle="--")

    ax.legend(loc="lower center", facecolor="#0d3320", labelcolor="white",
              fontsize=8, ncol=3)
    ax.set_title("Ball Recoveries — Location Profile by Pitch Third", color="white", fontsize=12, pad=10)
    return fig


def draw_high_turnovers():
    fig, ax, _ = _pitch()

    ax.fill_between([80, 120], [0, 0], [80, 80],
                    color=HIGHLIGHT, alpha=0.12, zorder=1)
    ax.text(100, 73, "High Turnover Zone (x > 80)", color=HIGHLIGHT,
            fontsize=9, ha="center", fontweight="bold")

    rng = np.random.default_rng(33)
    ht_x = rng.uniform(82, 118, 18)
    ht_y = rng.uniform(5,  75,  18)
    ax.scatter(ht_x, ht_y, color=HIGHLIGHT, s=120, zorder=5,
               edgecolors="white", lw=1.2, marker="*")

    ax.plot([80, 80], [0, 80], color="white", lw=1.5,
            linestyle="--", alpha=0.5)
    ax.text(100, 5, f"{len(ht_x)} high turnovers shown",
            color="white", fontsize=8, ha="center")

    from matplotlib.lines import Line2D
    legend_handles = [
        Line2D([0], [0], marker="*", color="w", markerfacecolor=HIGHLIGHT,
               markersize=11, label="High turnover location", markeredgewidth=0),
        mpatches.Patch(facecolor=HIGHLIGHT, alpha=0.12, label="High turnover zone (x > 80)"),
    ]
    ax.legend(handles=legend_handles, loc="lower left", facecolor="#0d3320",
              labelcolor="white", fontsize=8, framealpha=0.9)

    ax.set_title("High Turnovers — Ball Regains in Opponent Half", color="white", fontsize=12, pad=10)
    return fig


def draw_pitch_control():
    fig, ax, _ = _pitch((8, 5))

    # Simplified distance-based pitch control
    x_home = np.array([10, 25, 28, 28, 25, 48, 55, 62, 78, 85, 88])
    y_home = np.array([40, 15, 32, 50, 65, 40, 25, 55, 18, 42, 65])
    x_away = np.array([110, 95, 92, 92, 95, 72, 65, 58, 42, 35, 32])
    y_away = np.array([40,  65, 48, 30, 15, 40, 55, 25, 62, 38, 55])

    gx, gy = np.meshgrid(np.linspace(0, 120, 120), np.linspace(0, 80, 80))

    def min_dist(px, py, xs, ys):
        d = np.sqrt((px[..., None] - xs) ** 2 + (py[..., None] - ys) ** 2)
        return d.min(axis=-1)

    d_home = min_dist(gx, gy, x_home, y_home)
    d_away = min_dist(gx, gy, x_away, y_away)
    control = d_away / (d_home + d_away)

    ax.imshow(control, extent=[0, 120, 0, 80], origin="lower",
              cmap="RdBu", alpha=0.5, aspect="auto", vmin=0.2, vmax=0.8,
              zorder=1)

    ax.scatter(x_home, y_home, color=ATK_COLOR, s=150,
               edgecolors="white", lw=1, zorder=5)
    ax.scatter(x_away, y_away, color=DEF_COLOR,  s=150,
               edgecolors="white", lw=1, zorder=5)

    from matplotlib.lines import Line2D
    legend_handles = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor=ATK_COLOR,
               markersize=9, label="Home player", markeredgecolor="white", markeredgewidth=1),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=DEF_COLOR,
               markersize=9, label="Away player", markeredgecolor="white", markeredgewidth=1),
        mpatches.Patch(facecolor="#4444ff", alpha=0.4, label="Home controls space"),
        mpatches.Patch(facecolor="#ff4444", alpha=0.4, label="Away controls space"),
    ]
    ax.legend(handles=legend_handles, loc="lower center", ncol=2, facecolor="#0d3320",
              labelcolor="white", fontsize=8, framealpha=0.9)

    ax.set_title("Pitch Control Model — Territorial Probability", color="white", fontsize=12, pad=10)
    return fig


# ── Lookup maps ───────────────────────────────────────────────────────────────

CONCEPT_DIAGRAM_FUNCTIONS = {
    "xG (Expected Goals)":           draw_xg_shotmap,
    "Post-Shot xG (PSxG)":           draw_psxg_goalframe,
    "Progressive Passes":            draw_progressive_passes,
    "Progressive Carries":           draw_progressive_carries,
    "Field Tilt":                    draw_field_tilt,
    "Voronoi Diagrams / Space Control": draw_voronoi,
    "Heat Maps":                     draw_heatmap,
    "Pass Networks":                 draw_pass_network,
    "Radar Charts":                  draw_radar_chart,
    "Z-scores & Percentile Ranks":   draw_percentile_bars,
    "Ball Recoveries":               draw_ball_recoveries,
    "High Turnovers":                draw_high_turnovers,
    "Pitch Control Models":          draw_pitch_control,
}

CONCEPT_YOUTUBE_VIDEOS = {
    "Expected Assists (xA)": {
        "id":      "VuZtkGJeWR0",
        "title":   "Expected Assists (xA) in Football / Soccer: what is it?",
        "channel": "Friends of Tracking",
    },
    "On-Ball Value (OBV)": {
        "id":      "nNNTSwaQYA0",
        "title":   "StatsBomb's On-Ball Value (OBV) Model Explained",
        "channel": "StatsBomb",
    },
    "Event Data vs Tracking Data": {
        "id":      "fYqEnoOV9Po",
        "title":   "Introduction to Tracking Data in Football",
        "channel": "Friends of Tracking",
    },
    "StatsBomb Open Data": {
        "id":      "GDKAvoiPQmQ",
        "title":   "Get Football Data with StatsBomb API | Football in Python",
        "channel": "Football in Python",
    },
    "Wyscout / Opta Data Models": {
        "id":      "taZr5KIz8ms",
        "title":   "What is Wyscout?",
        "channel": "Tifo Football",
    },
    "Player Similarity & Clustering": {
        "id":      "rXHChgdXc0M",
        "title":   "How to do KMeans Clustering in Python for Soccer Analysis",
        "channel": "Soccer Analytics",
    },
    "Goalkeeper Analytics (PSxG)": {
        "id":      "wUCL3xJZmjA",
        "title":   "What Is Post-Shot xG (PSxG) And Why Does It Matter?",
        "channel": "Soccer Stats Vault",
    },
}


def get_concept_diagram(concept_name: str):
    fn = CONCEPT_DIAGRAM_FUNCTIONS.get(concept_name)
    return fn() if fn else None
