"""Anthropic lease extractor implementation."""

import anthropic
from pydantic import ValidationError

from lease_tool.extractors.lease_extractor import LeaseExtractor
from lease_tool.extractors.prompt import build_prompt, response_text, validate_response
from lease_tool.models import LeaseExtraction


class AnthropicLeaseExtractor(LeaseExtractor):
    """Extract and validate lease data using Anthropic."""

    def __init__(self, api_key: str, model: str) -> None:
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = model

    def extract(self, document_text: str) -> LeaseExtraction:
        """Call the model and retry once after a validation failure."""
        validation_error: str | None = None

        for attempt in range(2):
            prompt = build_prompt(document_text, validation_error)
            response = self.client.messages.create(
                model=self.model,
                max_tokens=4096,
                temperature=0,
                messages=[{"role": "user", "content": prompt}],
            )
            raw_text = response_text(response)
            try:
                return validate_response(raw_text)
            except (ValidationError, ValueError) as exc:
                validation_error = str(exc)
                if attempt == 0:
                    print("Response validation failed; retrying once...", flush=True)

        raise RuntimeError(
            "model response failed JSON/schema validation after one retry: "
            f"{validation_error}"
        )
