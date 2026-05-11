"""Click-based CLI for PNG to ICO/ICNS conversion."""

from __future__ import annotations

from pathlib import Path

import click

from image_conversion.conversions.png_to_icon.converter import ConversionRequest, PngToIconConverter
from image_conversion.conversions.png_to_icon.formats import OutputFormat
from image_conversion.exceptions import ImageConversionError


@click.group(context_settings={"help_option_names": ["-h", "--help"]})
def cli() -> None:
    """PNG to icon conversion tool."""
    return None


@cli.command("convert")
@click.option(
    "--input",
    "input_path",
    type=click.Path(path_type=Path, exists=True, dir_okay=False),
    required=True,
    help="Path to the source PNG image.",
)
@click.option(
    "--output",
    "output_path",
    type=click.Path(path_type=Path, dir_okay=False, exists=False),
    required=False,
    default=None,
    help="Optional output path. The suffix will be normalized to the chosen format.",
)
@click.option(
    "--format",
    "output_format",
    type=click.Choice([item.value for item in OutputFormat], case_sensitive=False),
    required=True,
    help="Target output format.",
)
@click.option(
    "--overwrite/--no-overwrite",
    default=False,
    show_default=True,
    help="Allow overwriting an existing output file.",
)
@click.option(
    "--verbose",
    is_flag=True,
    default=False,
    help="Print extra progress information.",
)
def convert(
    input_path: Path,
    output_path: Path | None,
    output_format: str,
    overwrite: bool,
    verbose: bool,
) -> None:
    """Convert a PNG into ICO or ICNS."""
    try:
        converter = PngToIconConverter()
        request = ConversionRequest(
            input_path=input_path,
            output_path=output_path,
            format=OutputFormat(output_format.lower()),
            overwrite=overwrite,
        )
        result = converter.convert(request)
    except ImageConversionError as exc:
        raise click.ClickException(str(exc)) from exc

    if verbose:
        click.echo(f"Input:  {result.input_path}")
        click.echo(f"Output: {result.output_path}")
        click.echo(f"Format: {result.format.value}")
        click.echo(f"Size:   {result.source_width}x{result.source_height}")
        click.echo(f"Icons:  {', '.join(f'{w}x{h}' for w, h in result.generated_sizes)}")

    click.secho(f"Created {result.output_path}", fg="green")