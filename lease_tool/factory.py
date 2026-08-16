"""Factory for the lease extraction pipeline."""

from lease_tool.config import MODEL
from lease_tool.extractors import AnthropicLeaseExtractor
from lease_tool.pipeline import ExtractionPipeline
from lease_tool.readers import PdfPlumberReader
from lease_tool.writers import OpenpyxlExtractionWriter


class LeaseToolFactory:
    """Assemble the lease extraction application."""

    @staticmethod
    def create_pipeline(api_key: str, model: str = MODEL) -> ExtractionPipeline:
        """Create a pipeline using the configured production components."""
        return ExtractionPipeline(
            reader=PdfPlumberReader(),
            extractor=AnthropicLeaseExtractor(api_key=api_key, model=model),
            writer=OpenpyxlExtractionWriter(),
        )
