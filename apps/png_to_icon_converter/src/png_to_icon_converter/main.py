"""Entry point for the png-to-icon CLI application."""

from __future__ import annotations

from .cli.converter_cli import cli


def main() -> None:
    """Run the command-line interface."""
    cli()


if __name__ == "__main__":
    main()