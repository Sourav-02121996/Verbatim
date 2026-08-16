#!/usr/bin/env python3
"""Command-line entry point for commercial lease extraction."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

import anthropic

from lease_tool.factory import LeaseToolFactory


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Extract key commercial lease fields from a PDF to Excel."
    )
    parser.add_argument("pdf_path", type=Path, help="path to a text-based lease PDF")
    parser.add_argument(
        "--output",
        type=Path,
        help="output .xlsx path (default: PDF path with an .xlsx suffix)",
    )
    return parser.parse_args()


def main() -> int:
    """Run the command-line extraction workflow."""
    args = parse_args()
    pdf_path = args.pdf_path.expanduser()
    output_path = (args.output or pdf_path.with_suffix(".xlsx")).expanduser()

    if not pdf_path.is_file():
        print(f"Error: PDF file not found: {pdf_path}", file=sys.stderr)
        return 1

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print(
            "Error: ANTHROPIC_API_KEY environment variable is not set",
            file=sys.stderr,
        )
        return 1

    try:
        pipeline = LeaseToolFactory.create_pipeline(api_key)
        pipeline.run(pdf_path, output_path)
    except anthropic.APIError as exc:
        print(f"Error: Anthropic API request failed: {exc}", file=sys.stderr)
        return 1
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"Error: unexpected failure: {exc}", file=sys.stderr)
        return 1

    print(f"Done: {output_path}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
