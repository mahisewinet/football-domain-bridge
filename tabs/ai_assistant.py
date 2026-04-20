import json
import os
from pathlib import Path

import streamlit as st

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).parent.parent / ".env")
except ImportError:
    pass

DATA_DIR = Path(__file__).parent.parent / "data"

SUGGESTED_QUESTIONS = [
    "What metrics would I use to detect gegenpressing in StatsBomb data?",
    "Explain PPDA like I'm building an AI agent from scratch",
    "Compare Guardiola and Klopp's data signatures",
    "Which analyst should I study first to understand pitch control?",
    "How do I build a pass network for a single match?",
    "What makes the Premier League different from La Liga analytically?",
]


def _build_system_prompt() -> str:
    def load(name):
        with open(DATA_DIR / name, encoding="utf-8") as f:
            return json.load(f)

    tactics  = load("tactics.json")
    concepts = load("concepts.json")
    whos_who = load("whos_who.json")
    leagues  = load("leagues.json")

    tactics_lean = [
        {"concept": c.get("name", ""), "definition": c.get("definition", "")[:80]}
        for phase in tactics.get("phases", [])
        for c in phase.get("concepts", [])
    ]

    src = concepts.get("categories", [{}])[0].get("concepts", []) if isinstance(concepts, dict) else concepts
    concepts_lean = [
        {"name": c.get("name", ""), "definition": c.get("definition", "")[:80]}
        for c in src
    ]

    people_lean = [
        {"name": p.get("name", ""), "role": p.get("role", ""), "metrics": p.get("key_metrics", [])}
        for cat in whos_who.get("categories", [])
        for p in cat.get("people", [])
    ]

    leagues_lean = [
        {"name": lg.get("name", ""), "style": lg.get("tactical_identity", "")[:80]}
        for lg in leagues
    ]

    return f"""You are a football analytics AI assistant inside the Football Domain Knowledge Bridge app, a reference tool for a data scientist learning football to build AI agents.

Answer questions about football tactics, data concepts, key people, and leagues through a data and AI lens. Be concise and practical. Write like a knowledgeable colleague, not a textbook. Never use em dashes.

When relevant, mention which metrics, event types, or StatsBomb fields an AI agent would use.

IMPORTANT: Only answer football analytics questions. If asked about anything else, say exactly: "I don't have knowledge on that topic. I can only help with football tactics, analytics, and AI agent development for football."

TACTICS: {json.dumps(tactics_lean, ensure_ascii=False)}
CONCEPTS: {json.dumps(concepts_lean, ensure_ascii=False)}
PEOPLE: {json.dumps(people_lean, ensure_ascii=False)}
LEAGUES: {json.dumps(leagues_lean, ensure_ascii=False)}
"""


def _get_client():
    try:
        from groq import Groq
    except ImportError:
        return None, "groq package not installed. Run: pip install groq"
    key = os.getenv("GROQ_API_KEY", "").strip()
    if not key:
        return None, "No GROQ_API_KEY found in .env file."
    return Groq(api_key=key), None


def _ask(client, messages: list[dict]) -> str:
    system = _build_system_prompt()
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "system", "content": system}] + messages,
            max_tokens=768,
            temperature=0.5,
        )
        return response.choices[0].message.content
    except Exception as e:
        msg = str(e)
        if "413" in msg or "rate_limit" in msg or "too large" in msg.lower():
            return "The conversation is getting too long for the free tier. Please click **Clear chat** below and start a new question."
        return f"Something went wrong: {msg}"


def render():
    st.header("🤖 AI Assistant")
    st.markdown(
        "Ask anything about football tactics, analytics concepts, key people, or leagues. "
        "The assistant knows everything in this app and answers through a data and AI lens."
    )

    client, err = _get_client()
    if not client:
        st.error(err)
        return

    # Initialise chat history
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []

    # Suggested questions (only shown when chat is empty)
    if not st.session_state.chat_messages:
        st.markdown("#### Try asking...")
        cols = st.columns(2)
        for i, q in enumerate(SUGGESTED_QUESTIONS):
            with cols[i % 2]:
                if st.button(q, key=f"suggest_{i}", use_container_width=True):
                    st.session_state.chat_messages.append({"role": "user", "content": q})
                    with st.spinner("Thinking..."):
                        reply = _ask(client, st.session_state.chat_messages)
                    st.session_state.chat_messages.append({"role": "assistant", "content": reply})
                    st.rerun()
        st.markdown("")

    # Render chat history
    for msg in st.session_state.chat_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat input
    if prompt := st.chat_input("Ask about tactics, metrics, players, leagues..."):
        st.session_state.chat_messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply = _ask(client, st.session_state.chat_messages)
            st.markdown(reply)

        st.session_state.chat_messages.append({"role": "assistant", "content": reply})

    # Clear chat button
    if st.session_state.chat_messages:
        st.markdown("")
        if st.button("Clear chat", key="clear_chat"):
            st.session_state.chat_messages = []
            st.rerun()
