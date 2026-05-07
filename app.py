from __future__ import annotations

import streamlit as st
from pathlib import Path

from config import app_config
from components.uploader import render_upload_card
from services.qa_service import answer_question

MAX_FILE_SIZE_MB = 2
MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024


def _load_styles() -> None:
    """Load external CSS from the assets directory."""
    css_path = Path(__file__).parent / "assets" / "styles.css"
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def _init_session_state() -> None:
    """Initialise all session state keys on first load."""
    defaults = {
        "chat_history": [],
        "current_document": None,
        "last_answered_question": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def _render_chat_history() -> None:
    """Render all previous questions and answers from session history."""
    for entry in st.session_state.chat_history:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(
            f'<p class="card-label">🙋 You asked</p>'
            f'<div class="answer-box" style="border-left-color:#a0aec0;">'
            f'{entry["question"]}</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<p class="card-label" style="margin-top:1rem;">🤖 Answer</p>'
            f'<div class="answer-box">{entry["answer"]}</div>',
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)


def _render_question_card() -> str | None:
    """Render the question input card and return the question or None."""
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(
        '<p class="card-label">💬 Ask Your Question</p>',
        unsafe_allow_html=True,
    )
    question = st.text_input(
        label="question_input",
        placeholder="e.g. What is the main topic of this document?",
        label_visibility="collapsed",
    )
    st.markdown("</div>", unsafe_allow_html=True)
    return question or None


def _handle_question(document_text: str, question: str) -> None:
    """
    Process a question only if it has not already been answered.

    This guard prevents Streamlit's automatic page reruns from
    triggering duplicate API calls and repeated chat entries.

    Args:
        document_text: The full text of the uploaded document.
        question: The question typed by the user.
    """
    if question == st.session_state.last_answered_question:
        return

    with st.spinner("Analysing your document..."):
        try:
            answer = answer_question(
                document_text=document_text,
                question=question,
                chat_history=st.session_state.chat_history,
            )
        except RuntimeError as e:
            st.error(str(e))
            return

    st.session_state.chat_history.append(
        {"question": question, "answer": answer}
    )
    st.session_state.last_answered_question = question
    st.rerun()


def main() -> None:
    st.set_page_config(
        page_title=app_config.page_title,
        page_icon=app_config.page_icon,
        layout=app_config.layout,
    )

    _load_styles()
    _init_session_state()

    st.markdown(
        '<h1 class="hero-title">🧠 DocMind AI</h1>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="hero-subtitle">Upload any document and ask it anything. '
        "Instant AI-powered answers.</p>",
        unsafe_allow_html=True,
    )

    document_text, filename = render_upload_card()

    if filename and filename != st.session_state.current_document:
        st.session_state.chat_history = []
        st.session_state.last_answered_question = None
        st.session_state.current_document = filename

    if st.session_state.chat_history:
        _render_chat_history()

    question = _render_question_card()

    if question and document_text:
        _handle_question(document_text, question)
    elif question and document_text is None:
        st.warning("Please upload a document before asking a question.")

    st.markdown(
        '<p class="footer">DocMind AI · Powered by OpenAI</p>',
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()