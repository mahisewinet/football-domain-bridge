"""
Entrypoint for the Football Domain Knowledge Bridge Streamlit app.
Runs top to bottom on every user interaction (except imports and cached functions).
"""

import streamlit as st

from utils.page_components import add_common_page_elements
from tabs import (
    tactical_encyclopedia,
    concept_library,
    pitch_map,
    whos_who,
    match_day_intel,
    league_guide,
    ai_assistant,
)

selected, sidebar_container = add_common_page_elements()

PAGES = {
    "📖 Tactical Encyclopedia": tactical_encyclopedia,
    "💡 Concept Library":       concept_library,
    "🗺️ Pitch Map":             pitch_map,
    "👤 Who's Who":             whos_who,
    "🏆 League Guide":          league_guide,
    "📅 Match Day Intel":       match_day_intel,
    "🤖 AI Assistant":          ai_assistant,
}

st.divider()
PAGES[selected].render()
