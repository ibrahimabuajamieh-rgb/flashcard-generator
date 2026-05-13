"""
pdf_parser.py
Extracts and cleans text from PDF files using pdfplumber.
"""

import pdfplumber


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extract all text from a PDF file.

    Args:
        pdf_path: Path to the PDF file.

    Returns:
        Extracted text as a single string.

    Raises:
        FileNotFoundError: If the PDF file does not exist.
        ValueError: If the PDF has no extractable text.
    """
    try:
        with pdfplumber.open(pdf_path) as pdf:
            pages_text = []
            for i, page in enumerate(pdf.pages):
                text = page.extract_text()
                if text:
                    pages_text.append(f"[Page {i + 1}]\n{text.strip()}")

        if not pages_text:
            raise ValueError(
                "No extractable text found in the PDF. "
                "The file may be scanned or image-based."
            )

        full_text = "\n\n".join(pages_text)
        return full_text

    except FileNotFoundError:
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")


def chunk_text(text: str, max_chars: int = 6000) -> list[str]:
    """
    Split text into chunks to avoid exceeding API token limits.

    Args:
        text: The full extracted text.
        max_chars: Maximum characters per chunk.

    Returns:
        List of text chunks.
    """
    paragraphs = text.split("\n\n")
    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:
        if len(current_chunk) + len(paragraph) + 2 <= max_chars:
            current_chunk += paragraph + "\n\n"
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = paragraph + "\n\n"

    if current_chunk.strip():
        chunks.append(current_chunk.strip())

    return chunks
