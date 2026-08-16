"""Extraction writer contract."""

from abc import ABC, abstractmethod
from pathlib import Path

from lease_tool.models import LeaseExtraction


class ExtractionWriter(ABC):
    """Contract for writing structured lease data."""

    @abstractmethod
    def write(self, extraction: LeaseExtraction, output_path: Path) -> None:
        """Write extraction data to the requested destination."""
