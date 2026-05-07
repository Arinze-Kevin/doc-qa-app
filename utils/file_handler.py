from __future__ import annotations

import pdfplumber


def extract_text(uploaded_file) -> str:
    """
    Extract and return the text content of an uploaded file.

    Supports .txt and .pdf file formats.

    Args:
        uploaded_file: A file object from Streamlit's file uploader.

    Returns:
        The extracted string content of the file.

    Raises:
        ValueError: If the file format is unsupported or the content
                    cannot be extracted.
    """
    filename = uploaded_file.name.lower()

    if filename.endswith(".txt"):
        return _extract_txt(uploaded_file)
    elif filename.endswith(".pdf"):
        return _extract_pdf(uploaded_file)
    else:
        raise ValueError(
            f"Unsupported file type for '{uploaded_file.name}'. "
            "Please upload a .txt or .pdf file."
        )


def _extract_txt(uploaded_file) -> str:
    """Read and decode a plain text file."""
    try:
        return uploaded_file.read().decode("utf-8")
    except UnicodeDecodeError as e:
        raise ValueError(
            f"Could not read '{uploaded_file.name}'. "
            "Please ensure it is a valid UTF-8 encoded text file."
        ) from e


def _extract_pdf(uploaded_file) -> str:
    """Extract text from all pages of a PDF file."""
    try:
        with pdfplumber.open(uploaded_file) as pdf:
            pages = [page.extract_text() or "" for page in pdf.pages]
            text = "\n\n".join(pages).strip()

        if not text:
            raise ValueError(
                f"No readable text found in '{uploaded_file.name}'. "
                "The PDF may be scanned or image-based."
            )
        return text
    except Exception as e:
        raise ValueError(
            f"Could not extract text from '{uploaded_file.name}': {e}"
        ) from e