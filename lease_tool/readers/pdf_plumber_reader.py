"""pdfplumber document reader implementation."""

from pathlib import Path

import pdfplumber

from lease_tool.readers.document_reader import DocumentReader


class PdfPlumberReader(DocumentReader):
    """Read text-based PDFs with pdfplumber."""

    def read(self, document_path: Path) -> str:
        """Extract every PDF page and prefix it with a page marker."""
        pages: list[str] = []
        try:
            with pdfplumber.open(document_path) as pdf:
                for page_number, page in enumerate(pdf.pages, start=1):
                    page_text = page.extract_text() or ""
                    pages.append(f"[Page {page_number}]\n{page_text}")
        except Exception as exc:
            raise RuntimeError(f"could not read PDF: {exc}") from exc

        full_text = "\n\n".join(pages)
        document_content = "".join(
            line
            for line in full_text.splitlines()
            if not line.startswith("[Page ")
        )
        if not pages or not document_content.strip():
            raise RuntimeError(
                "PDF contains no extractable text; "
                "confirm it is readable and text-based"
            )
        return full_text
