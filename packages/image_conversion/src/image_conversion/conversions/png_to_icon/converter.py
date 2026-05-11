"""PNG to ICO/ICNS conversion pipeline."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from PIL import Image

from ...exceptions import IconWriteError, UnsupportedFormatError
from ...models import ConversionRequest, ConversionResult
from .formats import OutputFormat, get_target_sizes
from .validator import resolve_output_path, validate_output_target, validate_png_input


@dataclass(frozen=True, slots=True)
class _PreparedImage:
    """Internal helper for the normalized square source image."""

    image: Image.Image
    width: int
    height: int


class PngToIconConverter:
    """
    Convert one PNG into either ICO or ICNS.

    The converter is intentionally format-agnostic at the CLI layer and keeps all
    image processing inside the reusable package.
    """

    def convert(self, request: ConversionRequest) -> ConversionResult:
        """
        Convert a PNG into the requested output format.

        Args:
            request: Conversion parameters.

        Returns:
            ConversionResult: Metadata for the generated file.
        """
        validated = validate_png_input(request.input_path)
        output_path = resolve_output_path(validated.input_path, request.output_path, request.format)
        output_path = validate_output_target(output_path, request.overwrite)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        prepared = self._load_and_prepare_image(validated.input_path)
        target_sizes = get_target_sizes(request.format)

        try:
            prepared.image.save(
                output_path,
                format=self._pillow_format(request.format),
                sizes=target_sizes,
            )
        except (OSError, ValueError) as exc:
            raise IconWriteError(
                f"Unable to write {request.format.value.upper()} file at: {output_path}"
            ) from exc

        return ConversionResult(
            input_path=validated.input_path,
            output_path=output_path,
            format=request.format,
            source_width=prepared.width,
            source_height=prepared.height,
            generated_sizes=target_sizes,
        )

    @staticmethod
    def _pillow_format(output_format: OutputFormat) -> str:
        if output_format == OutputFormat.ICO:
            return "ICO"
        if output_format == OutputFormat.ICNS:
            return "ICNS"
        raise UnsupportedFormatError(f"Unsupported output format: {output_format}")

    @staticmethod
    def _load_and_prepare_image(input_path: Path) -> _PreparedImage:
        """
        Load the PNG, normalize it to RGBA, and place it on a square transparent canvas.

        This removes metadata variance and avoids distortion by preserving aspect ratio.
        """
        with Image.open(input_path) as img:
            rgba = img.convert("RGBA")

        width, height = rgba.size
        square_side = max(width, height)
        canvas = Image.new("RGBA", (square_side, square_side), (0, 0, 0, 0))

        left = (square_side - width) // 2
        top = (square_side - height) // 2
        canvas.paste(rgba, (left, top), rgba)

        return _PreparedImage(image=canvas, width=width, height=height)