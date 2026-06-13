"""PDF resume text extraction utilities.

This file keeps PDF parsing separate from the Streamlit UI so the extraction
logic can be tested or reused independently.
"""

from __future__ import annotations

from io import BytesIO

from pypdf import PdfReader


def extract_text_from_pdf(uploaded_file) -> str:
    """Extract text from an uploaded PDF file-like object."""
    pdf_bytes = uploaded_file.getvalue()
    reader = PdfReader(BytesIO(pdf_bytes))

    pages_text: list[str] = []
    for page in reader.pages:
        text = page.extract_text() or ""
        if text.strip():
            pages_text.append(text.strip())

    return "\n\n".join(pages_text)
