from __future__ import annotations

from pathlib import Path

from click.testing import CliRunner
from PIL import Image

from png_to_icon_converter.cli.converter_cli import cli


def test_cli_convert_creates_ico(tmp_path: Path) -> None:
    input_png = tmp_path / "logo.png"
    output_ico = tmp_path / "logo.ico"

    Image.new("RGBA", (128, 128), (0, 128, 255, 255)).save(input_png)

    runner = CliRunner()
    result = runner.invoke(
        cli,
        [
            "convert",
            "--input",
            str(input_png),
            "--output",
            str(output_ico),
            "--format",
            "ico",
        ],
    )

    assert result.exit_code == 0, result.output
    assert output_ico.exists()
    assert output_ico.stat().st_size > 0