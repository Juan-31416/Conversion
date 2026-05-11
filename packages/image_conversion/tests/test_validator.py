from __future__ import annotations

from pathlib import Path

import pytest
from PIL import Image

from image_conversion.conversions.png_to_icon.formats import OutputFormat
from image_conversion.conversions.png_to_icon.validator import (
    resolve_output_path,
    validate_png_input,
)
from image_conversion.exceptions import InputValidationError


def test_validate_png_input_accepts_valid_png(tmp_path: Path) -> None:
    png_path = tmp_path / "sample.png"
    Image.new("RGBA", (32, 16), (255, 0, 0, 128)).save(png_path)

    result = validate_png_input(png_path)

    assert result.input_path == png_path
    assert result.width == 32
    assert result.height == 16
    assert result.mode in {"RGBA", "P", "RGB"}


def test_validate_png_input_rejects_non_png_extension(tmp_path: Path) -> None:
    bad_path = tmp_path / "sample.txt"
    bad_path.write_text("not an image", encoding="utf-8")

    with pytest.raises(InputValidationError):
        validate_png_input(bad_path)


def test_validate_png_input_rejects_invalid_png_signature(tmp_path: Path) -> None:
    bad_path = tmp_path / "sample.png"
    bad_path.write_bytes(b"not-a-real-png")

    with pytest.raises(InputValidationError):
        validate_png_input(bad_path)


def test_resolve_output_path_normalizes_suffix(tmp_path: Path) -> None:
    input_path = tmp_path / "logo.png"

    ico_path = resolve_output_path(input_path, None, OutputFormat.ICO)
    icns_path = resolve_output_path(input_path, tmp_path / "custom-name", OutputFormat.ICNS)

    assert ico_path.name == "logo.ico"
    assert icns_path.name == "custom-name.icns"