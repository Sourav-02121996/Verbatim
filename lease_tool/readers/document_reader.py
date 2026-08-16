"""Document reader contract."""

from abc import ABC, abstractmethod
from pathlib import Path


class DocumentReader(ABC):
    """Contract for turning a document into model-ready text."""

    @abstractmethod
    def read(self, document_path: Path) -> str:
        """Return all document text."""
