"""openpyxl extraction writer implementation."""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

from lease_tool.config import FIELD_NAMES
from lease_tool.models import LeaseExtraction
from lease_tool.writers.extraction_writer import ExtractionWriter


class OpenpyxlExtractionWriter(ExtractionWriter):
    """Write lease extraction data to an Excel workbook."""

    def write(self, extraction: LeaseExtraction, output_path: Path) -> None:
        """Create and save the formatted Extraction sheet."""
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Extraction"
        sheet.append(["Field", "Value", "Source Quote", "Confidence"])

        for cell in sheet[1]:
            cell.font = Font(bold=True)

        low_confidence_fill = PatternFill(fill_type="solid", fgColor="F4B183")
        values = extraction.model_dump()
        for row_number, field_name in enumerate(FIELD_NAMES, start=2):
            item = values[field_name]
            sheet.append(
                [field_name, item["value"], item["source_quote"], item["confidence"]]
            )
            if item["confidence"] < 0.6:
                sheet.cell(row=row_number, column=2).fill = low_confidence_fill

        widths = {1: 24, 2: 36, 3: 70, 4: 12}
        for column, width in widths.items():
            sheet.column_dimensions[get_column_letter(column)].width = width
        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = sheet.dimensions

        try:
            output_path.parent.mkdir(parents=True, exist_ok=True)
            workbook.save(output_path)
        except Exception as exc:
            raise RuntimeError(f"could not write Excel file: {exc}") from exc
