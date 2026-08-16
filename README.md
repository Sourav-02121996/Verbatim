# Commercial Lease Extractor

A small command-line tool that reads a text-based commercial lease PDF, sends
the complete document to Anthropic for structured extraction, and writes the
results to an Excel workbook.

## Setup

Python 3.11 or newer is required.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-api-key"
```

## Run

```bash
python extract.py path/to/lease.pdf
```

By default, this creates `path/to/lease.xlsx`. Use `--output` to choose another
location:

```bash
python extract.py path/to/lease.pdf --output results/lease-extraction.xlsx
```

The workbook contains one sheet named **Extraction** with these columns:

- **Field**: the name of the requested lease field
- **Value**: the extracted value, or `NOT_FOUND`
- **Source Quote**: a short verbatim supporting quote with a page marker when available
- **Confidence**: a score from 0.0 to 1.0

Value cells with confidence below 0.6 are highlighted in light orange. The
tool supports text-based PDFs only; it does not perform OCR on scanned files.

## Design

The CLI entry point is `extract.py`. Application classes live in the
`lease_tool` package and are grouped by responsibility:

```text
lease_tool/
├── models/       Pydantic extraction models
├── readers/      Document reader contract and pdfplumber implementation
├── extractors/   Lease extractor contract and Anthropic implementation
├── writers/      Output writer contract and openpyxl implementation
├── pipeline.py   Extraction workflow orchestration
├── factory.py    Production component construction
└── config.py     Model and field constants
```

`LeaseToolFactory` assembles the pdfplumber reader, Anthropic extractor, and
openpyxl writer into an `ExtractionPipeline`. Each component implements a small
interface so it can be replaced independently in tests or future versions.
