"""Gemini lease extractor implementation."""

from google import genai
from google.genai import types
from pydantic import ValidationError

from lease_tool.extractors.lease_extractor import LeaseExtractor
from lease_tool.extractors.prompt import build_prompt, validate_response
from lease_tool.models import LeaseExtraction


class GeminiLeaseExtractor(LeaseExtractor):
    """Extract and validate lease data using Gemini."""

    def __init__(self, api_key: str, model: str) -> None:
        self.client = genai.Client(api_key=api_key)
        self.model = model

    def extract(self, document_text: str) -> LeaseExtraction:
        """Call the model and retry once after a validation failure."""
        validation_error: str | None = None

        for attempt in range(2):
            response = self.client.models.generate_content(
                model=self.model,
                contents=build_prompt(document_text, validation_error),
                config=types.GenerateContentConfig(
                    max_output_tokens=4096,
                    temperature=0,
                    response_mime_type="application/json",
                    response_json_schema=LeaseExtraction.model_json_schema(),
                ),
            )
            if not response.text:
                raise RuntimeError("model returned no text content")
            try:
                return validate_response(response.text)
            except (ValidationError, ValueError) as exc:
                validation_error = str(exc)
                if attempt == 0:
                    print("Response validation failed; retrying once...", flush=True)

        raise RuntimeError(
            "model response failed JSON/schema validation after one retry: "
            f"{validation_error}"
        )
