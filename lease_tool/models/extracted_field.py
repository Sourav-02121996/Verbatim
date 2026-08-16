"""Model for an individual extracted field."""

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ExtractedField(BaseModel):
    """One extracted value with its supporting evidence."""

    model_config = ConfigDict(extra="forbid")

    value: str
    source_quote: str
    confidence: float = Field(ge=0.0, le=1.0)

    @field_validator("value")
    @classmethod
    def require_value(cls, value: str) -> str:
        """Reject blank values in favor of the explicit absence marker."""
        if value == "":
            raise ValueError('value must be non-empty; use "NOT_FOUND" if absent')
        return value

    @field_validator("source_quote")
    @classmethod
    def limit_quote_length(cls, value: str) -> str:
        """Keep source quotes below 25 whitespace-delimited words."""
        if len(value.split()) >= 25:
            raise ValueError("source_quote must contain fewer than 25 words")
        return value
