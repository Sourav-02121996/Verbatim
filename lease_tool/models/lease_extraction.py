"""Model for the complete lease extraction."""

from pydantic import BaseModel, ConfigDict

from lease_tool.models.extracted_field import ExtractedField


class LeaseExtraction(BaseModel):
    """Fixed extraction schema for a commercial lease."""

    model_config = ConfigDict(extra="forbid")

    tenant: ExtractedField
    landlord: ExtractedField
    premises_address: ExtractedField
    base_rent: ExtractedField
    commencement_date: ExtractedField
    expiration_date: ExtractedField
    term_length: ExtractedField
    renewal_options: ExtractedField
    escalation_clause: ExtractedField
    security_deposit: ExtractedField
    permitted_use: ExtractedField
