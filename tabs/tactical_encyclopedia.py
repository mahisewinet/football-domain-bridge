import io
import json
import matplotlib.pyplot as plt
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

from utils.pitch_diagrams import get_diagram, YOUTUBE_VIDEOS


def _load_tactics():
    path = Path(__file__).parent.parent / "data" / "tactics.json"
    with open(path) as f:
        return json.load(f)


def _render_youtube(name: str):
    video = YOUTUBE_VIDEOS.get(name)
    if not video:
        return
    vid_id = video["id"]
    st.markdown(f"**▶ Video — {video['title']}** &nbsp;·&nbsp; *{video['channel']}*",
                unsafe_allow_html=True)
    components.html(
        f"""
        <div style="display:flex; justify-content:center; padding:6px 0;">
            <iframe
                width="860" height="480"
                src="https://www.youtube.com/embed/{vid_id}"
                frameborder="0"
                allow="accelerometer; autoplay; clipboard-write;
                       encrypted-media; gyroscope; picture-in-picture; web-share"
                allowfullscreen
                style="border-radius:8px;">
            </iframe>
        </div>
        """,
        height=500,
    )


def _render_visual(name: str):
    fig = get_diagram(name)
    if fig is not None:
        st.markdown("**📊 Tactical Diagram**")
        buf = io.BytesIO()
        fig.savefig(buf, format="png", bbox_inches="tight", dpi=130)
        buf.seek(0)
        plt.close(fig)
        _, col, _ = st.columns([0.1, 0.8, 0.1])
        with col:
            st.image(buf, width=700)
    elif name in YOUTUBE_VIDEOS:
        st.markdown("**📺 Video Reference**")
        _render_youtube(name)


def _render_concept(concept: dict):
    with st.expander(f"**{concept['name']}**", expanded=False):
        st.markdown("**Definition**")
        st.markdown(concept["definition"])

        st.markdown("**Tactical Notes**")
        st.markdown(concept["tactical_notes"])

        _render_visual(concept["name"])


def render():
    st.header("📖 Tactical Encyclopedia")
    st.markdown(
        "Deep tactical concepts across the 4 phases of play. "
        "Each concept includes a definition, tactical notes, and a **diagram or embedded video**."
    )

    data = _load_tactics()
    phases = data["phases"]

    tabs = st.tabs([p["name"] for p in phases])

    for tab, phase in zip(tabs, phases):
        with tab:
            st.markdown(f"*{phase['description']}*")
            st.markdown(f"**{len(phase['concepts'])} concepts in this phase**")
            st.markdown("")
            for concept in phase["concepts"]:
                _render_concept(concept)
