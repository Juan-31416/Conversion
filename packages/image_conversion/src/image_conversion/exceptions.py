"""Custom exceptions for image conversion."""

from __future__ import annotations


class ImageConversionError(Exception):
    """Base error for all conversion failures."""


class InputValidationError(ImageConversionError):
    """Raised when the input file is not a valid PNG or is otherwise invalid."""


class OutputPathError(ImageConversionError):
    """Raised when the output path is invalid or unsafe to use."""


class UnsupportedFormatError(ImageConversionError):
    """Raised when the requested conversion format is not supported."""


class IconWriteError(ImageConversionError):
    """Raised when the icon file cannot be written."""