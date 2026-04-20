import streamlit as st

PAGES = [
    "📖 Tactical Encyclopedia",
    "💡 Concept Library",
    "🗺️ Pitch Map",
    "👤 Who's Who",
    "🏆 League Guide",
    "📅 Match Day Intel",
    "🤖 AI Assistant",
]


def _inject_css():
    st.markdown("""
    <style>
    /* ── Sidebar background ── */
    section[data-testid="stSidebar"] {
        background-color: #0d3320 !important;
    }

    /* ── Sidebar width — wide enough for all nav labels on one line ── */
    [data-testid="stSidebar"][aria-expanded="true"] > div:first-child {
        width: fit-content !important;
        min-width: 260px !important;
        max-width: 360px !important;
    }

    /* ── Sidebar text white ── */
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
        color: white !important;
        font-size: 1.05rem !important;
        white-space: nowrap !important;
    }

    /* ── Title: single line, no wrapping ── */
    section[data-testid="stSidebar"] h3 {
        font-size: 1rem !important;
        white-space: nowrap !important;
        overflow: visible !important;
    }

    /* ── Divider ── */
    section[data-testid="stSidebar"] hr {
        border-color: #2a6640 !important;
        margin: 0.5rem 0 !important;
    }

    /* ── Hide radio dots ── */
    section[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {
        display: none !important;
    }

    /* ── Nav item labels ── */
    section[data-testid="stSidebar"] div[role="radiogroup"] label {
        display: block !important;
        width: 100% !important;
        padding: 12px 18px !important;
        margin: 4px 0 !important;
        border-radius: 6px !important;
        font-size: 1.05rem !important;
        white-space: nowrap !important;
        overflow: visible !important;
        cursor: pointer !important;
        color: white !important;
    }

    /* ── Hover ── */
    section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
        background-color: #1a5c38 !important;
    }

    /* ── Active / selected ── */
    section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
        background-color: #1e6b40 !important;
        font-weight: 600 !important;
        border-left: 3px solid #5dbb7f !important;
        padding-left: 13px !important;
    }

    /* ── Remove gap between radio items ── */
    section[data-testid="stSidebar"] .stRadio > div {
        gap: 0 !important;
    }

    /* ── Global font sizes ── */
    .main .block-container p,
    .main .block-container li,
    .stMarkdown p,
    .stMarkdown li { font-size: 1rem !important; }

    .main h1 { font-size: 2rem !important; }
    .main h2 { font-size: 1.6rem !important; }
    .main h3 { font-size: 1.3rem !important; }
    .main h4 { font-size: 1.15rem !important; }

    /* ── Tab labels ── */
    .stTabs [data-baseweb="tab"] {
        font-size: 1rem !important;
        padding: 10px 20px !important;
    }

    /* ── Dataframe text ── */
    .stDataFrame td, .stDataFrame th { font-size: 0.95rem !important; }

    /* ── Expander label ── */
    .streamlit-expanderHeader { font-size: 1rem !important; }

    /* ── Buttons ── */
    .stButton > button { font-size: 1rem !important; }

    /* ── Alert boxes ── */
    .stAlert p { font-size: 1rem !important; }
    </style>
    """, unsafe_allow_html=True)


def add_common_page_elements():
    """
    Sets up page config, CSS, and sidebar navigation.
    Returns (selected_page, sidebar_container).
    """
    st.set_page_config(
        page_title="Football Domain Knowledge Bridge",
        page_icon="⚽",
        layout="wide",
    )

    _inject_css()

    with st.sidebar:
        st.markdown("### ⚽ Football Domain Bridge")
        st.divider()
        selected = st.radio(
            "Navigation",
            PAGES,
            label_visibility="collapsed",
        )

    sidebar_container = st.sidebar.container()
    return selected, sidebar_container
