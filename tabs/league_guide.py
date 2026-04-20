import json
import streamlit as st
from pathlib import Path


def _load_data():
    path = Path(__file__).parent.parent / "data" / "leagues.json"
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ── Glossary ──────────────────────────────────────────────────────────────────

GLOSSARY = [
    ("P",   "Played",          "Total matches played this season"),
    ("W",   "Won",             "Matches won"),
    ("D",   "Drawn",           "Matches ending level"),
    ("L",   "Lost",            "Matches lost"),
    ("GD",  "Goal Difference", "Goals scored minus goals conceded. Positive = more scored than conceded"),
    ("Pts", "Points",          "3 for a win, 1 for a draw, 0 for a loss"),
    ("xG",  "Expected Goals",  "Probability a shot results in a goal, based on location and type"),
    ("PPDA","Passes Per Defensive Action", "How many passes the opponent completes before your team makes a defensive action. Lower = more intense press"),
    ("OBV", "On-Ball Value",   "StatsBomb metric scoring every on-ball action by how much it increases or decreases the probability of scoring"),
    ("PSxG","Post-Shot xG",    "Expected goals recalculated after seeing exactly where the shot was aimed, inside the frame"),
    ("xA",  "Expected Assists","Probability that a pass leads to a goal, based on the chance it creates"),
    ("xT",  "Expected Threat", "How much a ball action (pass or carry) increases the probability of scoring in the next few actions"),
]


def _glossary_section():
    st.markdown("### 📖 Football Stats Glossary")
    st.markdown(
        "A quick reference for all the abbreviations and metrics used in this app "
        "and in football analytics generally."
    )
    st.markdown("")

    cols = st.columns(2)
    for i, (abbr, full, desc) in enumerate(GLOSSARY):
        with cols[i % 2]:
            st.markdown(
                f'<div style="background:#0d1f14;border-radius:10px;padding:14px 16px;'
                f'margin:6px 0;border-left:3px solid #4da6ff;">'
                f'<div style="display:flex;align-items:baseline;gap:10px;margin-bottom:4px;">'
                f'<span style="font-size:18px;font-weight:800;color:#4da6ff;">{abbr}</span>'
                f'<span style="font-size:14px;font-weight:600;color:#e2e8f0;">{full}</span>'
                f'</div>'
                f'<div style="font-size:13px;color:#9ca3af;">{desc}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )


# ── Metric chips ──────────────────────────────────────────────────────────────

def _metric_chips(metrics: list[str], color: str, bg: str):
    st.markdown(
        " ".join(
            f'<span style="background:{bg};color:{color};border:1px solid {color}55;'
            f'padding:4px 12px;border-radius:12px;font-size:13px;'
            f'margin:2px;display:inline-block;">{m}</span>'
            for m in metrics
        ),
        unsafe_allow_html=True,
    )


# ── League card ───────────────────────────────────────────────────────────────

def _render_league(league: dict):
    label = f"{league['flag']}  **{league['name']}** — *{league['country']}*"
    with st.expander(label, expanded=False):

        # Header banner
        st.markdown(
            f'<div style="background:#0d1f14;border-radius:12px;padding:20px 24px;'
            f'margin-bottom:16px;border-left:4px solid #4da6ff;">'
            f'<div style="font-size:28px;margin-bottom:6px;">{league["flag"]}</div>'
            f'<div style="font-size:22px;font-weight:800;color:#e2e8f0;">{league["name"]}</div>'
            f'<div style="font-size:13px;color:#9ca3af;margin-top:4px;">'
            f'{league["country"]} · Founded {league["founded"]} · {league["teams"]} teams</div>'
            f'<div style="font-size:14px;color:#4da6ff;margin-top:8px;font-style:italic;">'
            f'"{league["tagline"]}"</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

        # Tactical identity + data personality
        col_left, col_right = st.columns(2)

        with col_left:
            st.markdown("#### Tactical Identity")
            st.markdown(league["tactical_identity"])

            st.markdown("")
            st.markdown("#### Data Personality")
            st.markdown(league["data_personality"])

        with col_right:
            st.markdown("#### Metrics Typically High")
            _metric_chips(league["high_metrics"], "#4ade80", "#0d2e1a")

            st.markdown("")
            st.markdown("#### Metrics Typically Low")
            _metric_chips(league["low_metrics"], "#f87171", "#2e0d0d")

            st.markdown("")
            st.markdown("#### Analytics Landscape")
            st.markdown(league["analytics_landscape"])

        st.divider()

        # Key teams
        st.markdown("#### Key Teams to Watch")
        team_cols = st.columns(len(league["key_teams"]))
        for col, team in zip(team_cols, league["key_teams"]):
            with col:
                st.markdown(
                    f'<div style="background:#0d1f14;border-radius:10px;padding:14px 16px;height:100%;">'
                    f'<div style="font-size:20px;margin-bottom:6px;">{team["badge"]}</div>'
                    f'<div style="font-size:15px;font-weight:700;color:#e2e8f0;margin-bottom:6px;">'
                    f'{team["name"]}</div>'
                    f'<div style="font-size:13px;color:#9ca3af;">{team["why"]}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

        st.markdown("")

        # AI agent angle + fun fact
        col_ai, col_fact = st.columns(2)

        with col_ai:
            st.markdown("#### 🤖 AI Agent Angle")
            st.success(league["ai_agent_angle"])

        with col_fact:
            st.markdown("#### 💡 Fun Fact")
            st.markdown(
                f'<div style="border-left:3px solid #4da6ff;padding:10px 14px;'
                f'color:#cccccc;font-size:14px;background:#0d1f14;'
                f'border-radius:0 6px 6px 0;">'
                f'{league["fun_fact"]}</div>',
                unsafe_allow_html=True,
            )

        st.markdown("")


# ── Tab entry point ───────────────────────────────────────────────────────────

def render():
    st.header("🏆 League Guide")
    st.markdown(
        "Europe's top five leagues profiled through a data and AI lens. "
        "Each entry covers tactical identity, key metrics, standout clubs, and "
        "what an AI agent would focus on when analysing that league's data."
    )
    st.markdown("")

    leagues = _load_data()
    for league in leagues:
        _render_league(league)

    st.markdown("")
    st.divider()
    _glossary_section()
