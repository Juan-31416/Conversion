"""Reusable image conversion package for the monorepo."""

from .conversions.png_to_icon.converter import ConversionRequest, ConversionResult, PngToIconConverter
from .conversions.png_to_icon.formats import OutputFormat
from .exceptions import (
    IconWriteError,
    ImageConversionError,
    InputValidationError,
    OutputPathError,
    UnsupportedFormatError,
)

__all__ = [
    "ConversionRequest",
    "ConversionResult",
    "PngToIconConverter",
    "OutputFormat",
    "ImageConversionError",
    "InputValidationError",
    "OutputPathError",
    "UnsupportedFormatError",
    "IconWriteError",
]

__version__ = "0.1.0"