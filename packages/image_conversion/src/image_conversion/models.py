"""Data models for image conversion workflows."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .conversions.png_to_icon.formats import OutputFormat


@dataclass(frozen=True, slots=True)
class ConversionRequest:
    """Represents a conversion request from the CLI or another caller."""

    input_path: Path
    output_path: Path | None
    format: OutputFormat
    overwrite: bool = False


@dataclass(frozen=True, slots=True)
class ValidatedInput:
    """Validated input metadata for a PNG file."""

    input_path: Path
    file_size_bytes: int
    width: int
    height: int
    mode: str


@dataclass(frozen=True, slots=True)
class ConversionResult:
    """Represents the result of a successful conversion."""

    input_path: Path
    output_path: Path
    format: OutputFormat
    source_width: int
    source_height: int
    generated_sizes: tuple[tuple[int, int], ...]