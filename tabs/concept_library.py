import io
import json
import matplotlib.pyplot as plt
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

from utils.concept_diagrams import get_concept_diagram, CONCEPT_YOUTUBE_VIDEOS


def _load_concepts():
    path = Path(__file__).parent.parent / "data" / "concepts.json"
    with open(path) as f:
        return json.load(f)


def _render_youtube(name: str):
    video = CONCEPT_YOUTUBE_VIDEOS.get(name)
    if not video:
        return
    vid_id = video["id"]
    st.markdown(
        f"**▶ {video['title']}** &nbsp;·&nbsp; *{video['channel']}*",
        unsafe_allow_html=True,
    )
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
    fig = get_concept_diagram(name)
    if fig is not None:
        st.markdown("**📊 Diagram**")
        buf = io.BytesIO()
        fig.savefig(buf, format="png", bbox_inches="tight", dpi=130)
        buf.seek(0)
        plt.close(fig)
        _, col, _ = st.columns([0.1, 0.8, 0.1])
        with col:
            st.image(buf, width=700)
    elif name in CONCEPT_YOUTUBE_VIDEOS:
        st.markdown("**📺 Video Reference**")
        _render_youtube(name)


def _render_concept(concept: dict):
    with st.expander(f"**{concept['name']}**", expanded=False):
        st.markdown("**Definition**")
        st.markdown(concept["definition"])

        st.markdown("**Key Data Features**")
        for feat in concept["data_features"]:
            st.markdown(f"- `{feat}`")

        st.markdown("**Match Example**")
        st.info(concept["match_example"])

        _render_visual(concept["name"])



def render():
    st.header("💡 Concept Library")
    st.markdown(
        "Football analytics & data science concepts covering the metrics, models, and data structures "
        "used to measure and understand the game. Each entry includes key data features, "
        "a match example, and a diagram or video."
    )

    data = _load_concepts()
    categories = data["categories"]

    tabs = st.tabs([c["name"] for c in categories])

    for tab, category in zip(tabs, categories):
        with tab:
            st.markdown(f"*{category['description']}*")
            st.markdown(f"**{len(category['concepts'])} concepts in this category**")
            st.markdown("")
            for concept in category["concepts"]:
                _render_concept(concept)
