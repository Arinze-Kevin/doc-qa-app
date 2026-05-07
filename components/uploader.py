from __future__ import annotations

import streamlit as st
from utils.file_handler import extract_text

MAX_FILE_SIZE_MB = 2
MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024


def render_upload_card() -> tuple[str | None, str | None]:
    """
    Render the document upload card and return extracted text and filename.

    Validates file size before extraction. Files exceeding the limit are
    rejected with a clear error message.

    Returns:
        A tuple of (document_text, filename). Both values are None if no
        file has been uploaded or if validation fails.
    """
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(
        f'<p class="card-label">📄 Step 1 — Upload Your Document '
        f'<span style="color:#4a5568;font-size:0.75rem;text-transform:none;">'
        f'Max {MAX_FILE_SIZE_MB}MB</span></p>',
        unsafe_allow_html=True,
    )

    uploaded_file = st.file_uploader(
        label="upload_document",
        type=["txt", "pdf"],
        label_visibility="collapsed",
    )

    document_text = None
    filename = None

    if uploaded_file is not None:
        uploaded_file.seek(0, 2)
        file_size = uploaded_file.tell()
        uploaded_file.seek(0)

        if file_size > MAX_FILE_SIZE_BYTES:
            st.error(
                f"'{uploaded_file.name}' is too large "
                f"({file_size / (1024 * 1024):.1f}MB). "
                f"Please upload a file under {MAX_FILE_SIZE_MB}MB."
            )
        else:
            try:
                document_text = extract_text(uploaded_file)
                filename = uploaded_file.name
                st.markdown(
                    f'<p class="success-tag">✅ {filename} uploaded successfully</p>',
                    unsafe_allow_html=True,
                )
            except ValueError as e:
                st.error(str(e))

    st.markdown("</div>", unsafe_allow_html=True)
    return document_text, filename