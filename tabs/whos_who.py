import base64
import json
import requests
import streamlit as st
from pathlib import Path


def _load_data():
    path = Path(__file__).parent.parent / "data" / "whos_who.json"
    with open(path) as f:
        return json.load(f)


# ── Image sources ─────────────────────────────────────────────────────────────

WIKI_TITLES = {
    "Pep Guardiola":           "Pep_Guardiola",
    "Jürgen Klopp":            "Jürgen_Klopp",
    "Mikel Arteta":            "Mikel_Arteta",
    "Roberto De Zerbi":        "Roberto_De_Zerbi",
    "Thomas Tuchel":           "Thomas_Tuchel",
    "Xabi Alonso":             "Xabi_Alonso",
    "Carlo Ancelotti":         "Carlo_Ancelotti",
    "Antonio Conte":           "Antonio_Conte",
    "Mauricio Pochettino":     "Mauricio_Pochettino",
    "Kevin De Bruyne":         "Kevin_De_Bruyne",
    "Erling Haaland":          "Erling_Haaland",
    "Rodri":                   "Rodri_(footballer)",
    "Bukayo Saka":             "Bukayo_Saka",
    "Virgil van Dijk":         "Virgil_van_Dijk",
    "Lamine Yamal":            "Lamine_Yamal",
    "Trent Alexander-Arnold":  "Trent_Alexander-Arnold",
    "Mohamed Salah":           "Mohamed_Salah",
    "Pedri":                   "Pedri",
    "Kylian Mbappé":           "Kylian_Mbappé",
    "William Spearman":        "William_Spearman",
}

DIRECT_IMAGE_URLS = {
    "Ted Knutson":      "https://cdn.prod.website-files.com/68d6be744d7efccc2207f571/690d43f7d628061c8018af00_65da92adccc1b21e49cf9185_Knutson_Ted.jpeg",
    "Ian Graham":       "https://cdn.prod.website-files.com/68d6be744d7efccc2207f571/69594b5794c29fa09383356f_David_Vintiner_ian_graham_49176_1%20small.jpg",
    "Sarah Rudd":       "https://cdn.prod.website-files.com/68d6be744d7efccc2207f571/68d6be744d7efccc220807e0_Rudd_Sarah.avif",
    "David Sumpter":    "https://uu.se/images/200.281eec13195c8a4b92119ce5/1743091385975/N7-525.jpg",
    "StatsBomb":        "https://raw.githubusercontent.com/statsbomb/logos/main/HudlStatsbomb_Python.svg",
    "Javier Fernández": "https://cdn.prod.website-files.com/68d6be744d7efccc2207f571/690d43acbd1ed8d8b4840696_5f7b9cfa44bfe3f4bdf8df5c_javier_fernandez_fcb_profile_picture-768x768.png",
    "Laurie Shaw":      "https://cdn.prod.website-files.com/68d6be744d7efccc2207f571/690d43c31e930aeff2b683b2_65d6bc582bd4ccd6dfff0caf_Shaw_Laurie.jpeg",
    "Rodri":            "https://upload.wikimedia.org/wikipedia/commons/4/41/RODRI_-_SWE_vs_ESP_-_UEFA_EURO_2020_QUALIFIERS_-_2019.10.15_%28cropped%29.jpg",
}

LOGO_ENTRIES = {"StatsBomb", "Friends of Tracking"}


@st.cache_data(show_spinner=False)
def _download_as_data_uri(url: str) -> str | None:
    """Download image bytes from a resolved URL and return as base64 data URI."""
    try:
        r = requests.get(
            url, timeout=8,
            headers={"User-Agent": "Mozilla/5.0 (compatible; football-domain-bridge/1.0)"},
        )
        if r.status_code != 200:
            return None
        ct = r.headers.get("content-type", "image/jpeg").split(";")[0].strip()
        if "svg" in ct or url.endswith(".svg"):
            ct = "image/svg+xml"
        elif "avif" in ct or url.endswith(".avif"):
            ct = "image/avif"
        elif "png" in url or "png" in ct:
            ct = "image/png"
        else:
            ct = "image/jpeg"
        b64 = base64.b64encode(r.content).decode()
        return f"data:{ct};base64,{b64}"
    except Exception:
        return None


def _get_data_uri(name: str) -> str | None:
    """Resolve name → URL, then download as base64 data URI.
    Cache is keyed on the URL so adding a new URL for a name always fetches fresh."""
    url = DIRECT_IMAGE_URLS.get(name)
    if not url:
        title = WIKI_TITLES.get(name)
        if not title:
            return None
        try:
            r = requests.get(
                f"https://en.wikipedia.org/api/rest_v1/page/summary/{title}",
                timeout=5,
                headers={"User-Agent": "football-domain-bridge/1.0"},
            )
            if r.status_code == 200:
                url = r.json().get("thumbnail", {}).get("source")
        except Exception:
            return None
    if not url:
        return None
    return _download_as_data_uri(url)


# ── Avatar fallback ───────────────────────────────────────────────────────────

_AVATAR_COLORS = [
    ("#4da6ff", "#1a3a5c"),
    ("#5dbb7f", "#1a3d2b"),
    ("#ff9f40", "#3d2a10"),
    ("#c084fc", "#2d1a40"),
    ("#f472b6", "#3d1a2d"),
    ("#34d399", "#0d3328"),
]


def _avatar_color(name: str):
    return _AVATAR_COLORS[sum(ord(c) for c in name) % len(_AVATAR_COLORS)]


def _initials(name: str) -> str:
    parts = name.split()
    return (parts[0][0] + parts[-1][0]).upper() if len(parts) >= 2 else name[:2].upper()


# ── Profile header ────────────────────────────────────────────────────────────

def _render_header(person: dict):
    name    = person["name"]
    is_logo = name in LOGO_ENTRIES
    border_color, bg_color = _avatar_color(name)
    data_uri = _get_data_uri(name)

    if data_uri:
        if is_logo:
            photo_html = (
                f'<div style="width:140px;height:140px;border-radius:16px;'
                f'background:#0d3320;border:2.5px solid {border_color};'
                f'display:flex;align-items:center;justify-content:center;'
                f'margin:0 auto;overflow:hidden;padding:12px;box-sizing:border-box;">'
                f'<img src="{data_uri}" style="width:100%;height:auto;object-fit:contain;">'
                f'</div>'
            )
        else:
            photo_html = (
                f'<img src="{data_uri}" '
                f'style="width:140px;height:140px;object-fit:cover;'
                f'object-position:top center;border-radius:50%;'
                f'border:3px solid {border_color};display:block;margin:0 auto;">'
            )
    else:
        photo_html = (
            f'<div style="width:140px;height:140px;border-radius:50%;'
            f'background:{bg_color};border:3px solid {border_color};'
            f'display:flex;align-items:center;justify-content:center;'
            f'font-size:46px;font-weight:800;color:{border_color};'
            f'margin:0 auto;font-family:sans-serif;">'
            f'{_initials(name)}'
            f'</div>'
        )

    st.markdown(
        f'<div style="text-align:center;padding:16px 0 6px 0;">'
        f'{photo_html}'
        f'<div style="color:white;font-size:20px;font-weight:700;'
        f'margin-top:12px;line-height:1.3;">{name}</div>'
        f'<div style="color:#aaaaaa;font-size:13px;margin-top:4px;">'
        f'{person["role"]}</div>'
        f'<div style="font-size:18px;margin-top:5px;">{person["flag"]}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


# ── Metric tags ───────────────────────────────────────────────────────────────

def _metric_tags(metrics: list[str]):
    st.markdown(
        " ".join(
            f'<span style="background:#0d3320;color:#4da6ff;'
            f'border:1px solid #4da6ff55;padding:4px 12px;'
            f'border-radius:12px;font-size:12px;margin:2px;display:inline-block;">'
            f'{m}</span>'
            for m in metrics
        ),
        unsafe_allow_html=True,
    )


# ── Person card ───────────────────────────────────────────────────────────────

def _render_person(person: dict):
    with st.expander(
        f"{person['flag']}  **{person['name']}** — *{person['role']}*",
        expanded=False,
    ):
        _render_header(person)
        st.divider()

        col_left, col_right = st.columns([1, 1])

        with col_left:
            st.markdown("#### Data Style")
            st.markdown(person["data_style"])
            st.markdown("")
            st.markdown("#### Known For")
            st.info(person["known_for"])

        with col_right:
            st.markdown("#### Key Metrics")
            _metric_tags(person["key_metrics"])
            st.markdown("")
            st.markdown("#### 🤖 AI Agent Angle")
            st.success(person["ai_angle"])

        st.markdown("")
        st.markdown("#### 💡 Fun Fact")
        st.markdown(
            f'<div style="border-left:3px solid #4da6ff;padding:8px 14px;'
            f'color:#cccccc;font-size:14px;background:#0d1f14;'
            f'border-radius:0 6px 6px 0;">'
            f'{person["fun_fact"]}</div>',
            unsafe_allow_html=True,
        )
        st.markdown("")


# ── Tab entry point ───────────────────────────────────────────────────────────

def render():
    st.header("👤 Who's Who")
    st.markdown(
        "Notable coaches, players, and analysts in football, each profiled through a "
        "**data & AI lens**. Understand what metrics define their style, and how an AI "
        "agent would detect or analyse their signature in event data."
    )
    st.markdown("")

    data = _load_data()
    categories = data["categories"]
    tabs = st.tabs([c["name"] for c in categories])

    for tab, category in zip(tabs, categories):
        with tab:
            st.markdown(f"*{category['description']}*")
            st.markdown(f"**{len(category['people'])} profiles in this category**")
            st.markdown("")
            for person in category["people"]:
                _render_person(person)
