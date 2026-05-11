"""Supported output formats and their icon size tables."""

from __future__ import annotations

from enum import StrEnum


class OutputFormat(StrEnum):
    """Supported output formats."""

    ICO = "ico"
    ICNS = "icns"


ICO_SIZES: tuple[tuple[int, int], ...] = (
    (16, 16),
    (24, 24),
    (32, 32),
    (48, 48),
    (64, 64),
    (128, 128),
    (256, 256),
)

ICNS_SIZES: tuple[tuple[int, int], ...] = (
    (16, 16),
    (32, 32),
    (64, 64),
    (128, 128),
    (256, 256),
    (512, 512),
    (1024, 1024),
)


def get_target_sizes(output_format: OutputFormat) -> tuple[tuple[int, int], ...]:
    """Return the canonical size set for the requested format."""

    if output_format == OutputFormat.ICO:
        return ICO_SIZES
    if output_format == OutputFormat.ICNS:
        return ICNS_SIZES

    raise ValueError(f"Unsupported output format: {output_format}")
    