"""Lease extractor contract."""

from abc import ABC, abstractmethod

from lease_tool.models import LeaseExtraction


class LeaseExtractor(ABC):
    """Contract for extracting structured lease data."""

    @abstractmethod
    def extract(self, document_text: str) -> LeaseExtraction:
        """Return validated lease data."""
