"""Lease extraction pipeline."""

from pathlib import Path

from lease_tool.extractors import LeaseExtractor
from lease_tool.readers import DocumentReader
from lease_tool.writers import ExtractionWriter


class ExtractionPipeline:
    """Coordinate document reading, extraction, and output writing."""

    def __init__(
        self,
        reader: DocumentReader,
        extractor: LeaseExtractor,
        writer: ExtractionWriter,
    ) -> None:
        self.reader = reader
        self.extractor = extractor
        self.writer = writer

    def run(self, pdf_path: Path, output_path: Path) -> None:
        """Run the complete extraction pipeline."""
        print(f"Parsing PDF: {pdf_path}", flush=True)
        document_text = self.reader.read(pdf_path)
        print("Calling model...", flush=True)
        extraction = self.extractor.extract(document_text)
        print(f"Writing output: {output_path}", flush=True)
        self.writer.write(extraction, output_path)
