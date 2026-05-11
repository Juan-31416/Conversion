"""Validation helpers for PNG input and output path normalization."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, UnidentifiedImageError

from ...exceptions import InputValidationError, OutputPathError
from ...models import ValidatedInput
from .formats import OutputFormat

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_PIXELS = 50_000_000


def validate_png_input(input_path: Path, max_pixels: int = MAX_PIXELS) -> ValidatedInput:
    """
    Validate that the provided file is a real PNG and is safe to process.

    Args:
        input_path: Candidate PNG file.
        max_pixels: Maximum allowed pixel count to avoid pathological inputs.

    Returns:
        ValidatedInput: Normalized metadata for the PNG.

    Raises:
        InputValidationError: If the file is missing, invalid, or unsafe.
    """
    candidate = input_path.expanduser()

    if not candidate.exists():
        raise InputValidationError(f"Input file does not exist: {candidate}")
    if not candidate.is_file():
        raise InputValidationError(f"Input path is not a file: {candidate}")
    if candidate.suffix.lower() != ".png":
        raise InputValidationError(f"Input file must have .png extension: {candidate}")

    file_size_bytes = candidate.stat().st_size
    if file_size_bytes <= 0:
        raise InputValidationError(f"Input file is empty: {candidate}")

    with candidate.open("rb") as fh:
        header = fh.read(8)
    if header != PNG_SIGNATURE:
        raise InputValidationError(f"Input file is not a valid PNG signature: {candidate}")

    try:
        with Image.open(candidate) as img:
            img.verify()

        with Image.open(candidate) as img:
            img.load()
            width, height = img.size
            mode = img.mode
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        raise InputValidationError(f"Input file cannot be read as a valid PNG: {candidate}") from exc

    if width <= 0 or height <= 0:
        raise InputValidationError(f"PNG has invalid dimensions: {candidate}")
    if width * height > max_pixels:
        raise InputValidationError(
            f"PNG is too large to process safely ({width}x{height} pixels): {candidate}"
        )

    return ValidatedInput(
        input_path=candidate,
        file_size_bytes=file_size_bytes,
        width=width,
        height=height,
        mode=mode,
    )


def resolve_output_path(
    input_path: Path,
    output_path: Path | None,
    output_format: OutputFormat,
) -> Path:
    """
    Build a deterministic output path for the requested format.

    If output_path is provided, its suffix is normalized to the requested format.
    If not provided, the output is derived from the input stem.
    """
    suffix = f".{output_format.value}"
    base = output_path.expanduser() if output_path is not None else input_path.expanduser().with_suffix(suffix)
    return base.with_suffix(suffix)


def validate_output_target(output_path: Path, overwrite: bool) -> Path:
    """
    Validate the final output target before writing.

    Raises:
        OutputPathError: If the path is unsafe or already exists without overwrite.
    """
    candidate = output_path.expanduser()

    if candidate.exists() and candidate.is_dir():
        raise OutputPathError(f"Output path is a directory: {candidate}")

    if candidate.exists() and not overwrite:
        raise OutputPathError(f"Output file already exists and overwrite is disabled: {candidate}")

    if candidate.parent.exists() and not candidate.parent.is_dir():
        raise OutputPathError(f"Output parent is not a directory: {candidate.parent}")

    return candidate