import os
from datetime import datetime
from pathlib import Path

import requests
import streamlit as st

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).parent.parent / ".env")
except ImportError:
    pass

API_BASE = "https://api.football-data.org/v4"

COMPETITIONS = {
    "🏴󠁧󠁢󠁥󠁮󠁧󠁿  Premier League": "PL",
    "🇪🇸  La Liga":              "PD",
    "🇩🇪  Bundesliga":           "BL1",
    "🇮🇹  Serie A":              "SA",
    "🇫🇷  Ligue 1":              "FL1",
}

# Zone colors per position in standings
_CL_COLOR      = "#3b82f6"   # blue  — Champions League
_EL_COLOR      = "#f97316"   # orange — Europa League
_REL_COLOR     = "#ef4444"   # red   — Relegation
_NEUTRAL_COLOR = "#1e3a28"   # dark green card bg

# How many teams qualify / get relegated per league
_ZONES = {
    "PL":  {"cl": 4, "el": 2, "conf": 0, "total": 20, "rel": 3},
    "PD":  {"cl": 4, "el": 2, "conf": 0, "total": 20, "rel": 3},
    "BL1": {"cl": 4, "el": 2, "conf": 0, "total": 18, "rel": 2},
    "SA":  {"cl": 4, "el": 2, "conf": 0, "total": 20, "rel": 3},
    "FL1": {"cl": 3, "el": 2, "conf": 0, "total": 18, "rel": 3},
}


def _api_key() -> str:
    return os.getenv("FOOTBALL_DATA_API_KEY", "").strip()


@st.cache_data(ttl=300, show_spinner=False)
def _fetch(path: str, params: dict | None = None) -> dict | None:
    key = _api_key()
    if not key:
        return None
    try:
        r = requests.get(
            f"{API_BASE}/{path}",
            headers={"X-Auth-Token": key},
            params=params or {},
            timeout=10,
        )
        data = r.json()
        if r.status_code != 200:
            return {"error": r.status_code, "message": data.get("message", "")}
        return data
    except Exception as e:
        return {"error": str(e)}


def _fmt_date(utc_str: str) -> str:
    try:
        dt = datetime.fromisoformat(utc_str.replace("Z", "+00:00"))
        return dt.strftime("%a %d %b  •  %H:%M UTC")
    except Exception:
        return utc_str


def _result_colors(match: dict):
    ft = match.get("score", {}).get("fullTime", {})
    h, a = ft.get("home"), ft.get("away")
    if h is None:
        return "#ffffff", "#ffffff"
    if h > a:
        return "#4ade80", "#9ca3af"   # home win: green home, grey away
    if a > h:
        return "#9ca3af", "#4ade80"   # away win
    return "#fbbf24", "#fbbf24"       # draw: gold both


def _match_cards_html(matches: list[dict], show_score: bool) -> str:
    cards = []
    for m in matches:
        date_str = _fmt_date(m.get("utcDate", ""))
        md = m.get("matchday", "")
        home = m["homeTeam"].get("shortName") or m["homeTeam"].get("name", "")
        away = m["awayTeam"].get("shortName") or m["awayTeam"].get("name", "")

        ft = m.get("score", {}).get("fullTime", {})
        h_goals, a_goals = ft.get("home"), ft.get("away")

        if show_score and h_goals is not None:
            h_col, a_col = _result_colors(m)
            score_html = (
                f'<div style="min-width:70px;text-align:center;'
                f'font-size:22px;font-weight:800;color:#e2e8f0;'
                f'background:#0d1f14;border-radius:8px;padding:4px 10px;">'
                f'{h_goals}&nbsp;–&nbsp;{a_goals}</div>'
            )
        else:
            h_col = a_col = "#e2e8f0"
            score_html = (
                '<div style="min-width:70px;text-align:center;'
                'font-size:14px;font-weight:600;color:#4da6ff;'
                'letter-spacing:2px;">VS</div>'
            )

        cards.append(f"""
        <div style="background:#0d1f14;border-radius:12px;padding:12px 18px;
                    margin:8px 0;border:1px solid #1e3a28;">
          <div style="color:#6b7280;font-size:11px;margin-bottom:8px;
                      letter-spacing:0.5px;">
            {date_str}&nbsp;&nbsp;·&nbsp;&nbsp;Matchday {md}
          </div>
          <div style="display:flex;align-items:center;gap:10px;">
            <div style="flex:1;text-align:right;font-size:14px;font-weight:700;
                        color:{h_col};">{home}</div>
            {score_html}
            <div style="flex:1;text-align:left;font-size:14px;font-weight:700;
                        color:{a_col};">{away}</div>
          </div>
        </div>
        """)

    return "".join(cards)


def _standings_html(table: list[dict], code: str) -> str:
    zones = _ZONES.get(code, {"cl": 4, "el": 2, "conf": 0, "total": 20, "rel": 3})
    total = zones["total"]
    cl_end   = zones["cl"]
    el_end   = zones["cl"] + zones["el"]
    rel_start = total - zones["rel"] + 1

    def zone_color(pos):
        if pos <= cl_end:      return _CL_COLOR
        if pos <= el_end:      return _EL_COLOR
        if pos >= rel_start:   return _REL_COLOR
        return "transparent"

    header = """
    <div style="display:grid;grid-template-columns:32px 1fr 36px 36px 36px 36px 50px 50px;
                gap:4px;padding:6px 12px;color:#6b7280;font-size:11px;
                font-weight:600;letter-spacing:0.5px;text-transform:uppercase;">
      <div>#</div><div>Team</div><div style="text-align:center">P</div>
      <div style="text-align:center">W</div><div style="text-align:center">D</div>
      <div style="text-align:center">L</div>
      <div style="text-align:center">GD</div><div style="text-align:center">Pts</div>
    </div>"""

    rows = []
    for row in table:
        pos  = row["position"]
        team = row.get("team", {})
        name = team.get("shortName") or team.get("name", "")
        zc   = zone_color(pos)
        border = f"border-left:3px solid {zc};" if zc != "transparent" else "border-left:3px solid #1e3a28;"
        pts_color = "#4da6ff" if pos == 1 else "#e2e8f0"

        rows.append(f"""
        <div style="display:grid;grid-template-columns:32px 1fr 36px 36px 36px 36px 50px 50px;
                    gap:4px;padding:8px 12px;background:#0d1f14;border-radius:8px;
                    margin:3px 0;{border}align-items:center;">
          <div style="color:#9ca3af;font-size:12px;font-weight:600;">{pos}</div>
          <div style="color:#e2e8f0;font-size:13px;font-weight:600;">{name}</div>
          <div style="text-align:center;color:#9ca3af;font-size:12px;">{row['playedGames']}</div>
          <div style="text-align:center;color:#4ade80;font-size:12px;">{row['won']}</div>
          <div style="text-align:center;color:#fbbf24;font-size:12px;">{row['draw']}</div>
          <div style="text-align:center;color:#f87171;font-size:12px;">{row['lost']}</div>
          <div style="text-align:center;color:#9ca3af;font-size:12px;">
            {'+' if row['goalDifference'] > 0 else ''}{row['goalDifference']}
          </div>
          <div style="text-align:center;color:{pts_color};font-size:13px;font-weight:800;">
            {row['points']}
          </div>
        </div>""")

    legend = f"""
    <div style="display:flex;gap:16px;margin-top:10px;padding:8px 12px;">
      <span style="font-size:11px;color:#6b7280;">
        <span style="color:{_CL_COLOR};font-weight:700;">■</span> Champions League
      </span>
      <span style="font-size:11px;color:#6b7280;">
        <span style="color:{_EL_COLOR};font-weight:700;">■</span> Europa League
      </span>
      <span style="font-size:11px;color:#6b7280;">
        <span style="color:{_REL_COLOR};font-weight:700;">■</span> Relegation
      </span>
    </div>"""

    return f'<div style="border-radius:12px;overflow:hidden;">{header}{"".join(rows)}{legend}</div>'


def _section_header(title: str, subtitle: str = ""):
    sub = f'<div style="color:#6b7280;font-size:13px;margin-top:3px;">{subtitle}</div>' if subtitle else ""
    st.markdown(
        f'<div style="margin:16px 0 8px 0;">'
        f'<div style="font-size:18px;font-weight:700;">{title}</div>'
        f'{sub}</div>',
        unsafe_allow_html=True,
    )


def _render_league(code: str):
    session_key = f"loaded_{code}"

    if not st.session_state.get(session_key):
        st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns([1, 1, 4])
        with col1:
            if st.button("Load data", key=f"btn_{code}", use_container_width=True):
                st.session_state[session_key] = True
                st.rerun()
        return

    col_fix, col_res = st.columns(2)

    with col_fix:
        with st.spinner(""):
            sched = _fetch(f"competitions/{code}/matches", {"status": "SCHEDULED"})

        if not sched or "error" in sched:
            _section_header("Upcoming Fixtures")
            st.warning(sched.get("message", "Could not load fixtures.") if sched else "Could not load fixtures.")
        else:
            matches = sched.get("matches", [])
            next_md = matches[0].get("matchday") if matches else "?"
            upcoming = [m for m in matches if m.get("matchday") == next_md]
            _section_header("Upcoming Fixtures", f"Matchday {next_md} · {len(upcoming)} matches")
            if upcoming:
                st.markdown(_match_cards_html(upcoming, show_score=False), unsafe_allow_html=True)
            else:
                st.caption("No upcoming fixtures found.")

    with col_res:
        with st.spinner(""):
            finished = _fetch(f"competitions/{code}/matches", {"status": "FINISHED"})

        if not finished or "error" in finished:
            _section_header("Recent Results")
            st.warning(finished.get("message", "Could not load results.") if finished else "Could not load results.")
        else:
            matches = finished.get("matches", [])
            last_md = matches[-1].get("matchday") if matches else "?"
            recent = [m for m in matches if m.get("matchday") == last_md]
            _section_header("Recent Results", f"Matchday {last_md} · {len(recent)} matches")
            if recent:
                st.markdown(_match_cards_html(recent, show_score=True), unsafe_allow_html=True)
            else:
                st.caption("No results found.")

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
    _section_header("Standings", "Updated every 5 minutes")

    with st.spinner(""):
        data = _fetch(f"competitions/{code}/standings")

    if not data or "error" in data:
        st.warning("Could not load standings.")
    else:
        table = data.get("standings", [{}])[0].get("table", [])
        if table:
            st.markdown(_standings_html(table, code), unsafe_allow_html=True)
        else:
            st.caption("No standings available.")


def render():
    st.header("📅 Match Day Intel")
    st.markdown(
        "Live fixtures, results, and standings for Europe's top five leagues, "
        "updated every 5 minutes via the football-data.org API."
    )

    if not _api_key():
        st.error(
            "No API key found. Add `FOOTBALL_DATA_API_KEY=your_key` to the `.env` file "
            "in the project root. Get a free key at football-data.org."
        )
        return

    if "loaded_PL" not in st.session_state:
        st.session_state["loaded_PL"] = True

    st.markdown("")
    tabs = st.tabs(list(COMPETITIONS.keys()))
    for tab, (_, code) in zip(tabs, COMPETITIONS.items()):
        with tab:
            _render_league(code)
