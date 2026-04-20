import io

import matplotlib.pyplot as plt
import streamlit as st

from utils.pitch_map_plots import PITCH_MAP_PLOTS


def _render_plot(plot: dict):
    st.markdown(f"### {plot['title']}")

    fig = plot["draw"]()
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight", dpi=130)
    buf.seek(0)
    plt.close(fig)

    _, col, _ = st.columns([0.1, 0.8, 0.1])
    with col:
        st.image(buf, width=700)

    with st.expander("💬 Explain this"):
        st.markdown(plot["explanation"])


def render():
    st.header("🗺️ Pitch Map")
    st.markdown(
        "A gallery of football pitch visualisations, the plots data scientists build "
        "when working with event data. Each diagram has an **Explain this** toggle "
        "for a plain-English breakdown of what it shows and why it matters for AI agent development."
    )
    st.markdown("")

    for i, plot in enumerate(PITCH_MAP_PLOTS):
        _render_plot(plot)
        if i < len(PITCH_MAP_PLOTS) - 1:
            st.divider()
