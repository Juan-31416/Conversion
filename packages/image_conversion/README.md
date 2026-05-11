# image_conversion

Reusable image conversion library for the monorepo.

## Purpose

Core logic for converting images between formats. Designed to be consumed by CLI apps, APIs, and desktop apps without duplicating conversion logic.

Currently supported conversions:

| Input | Output | Module |
|-------|--------|--------|
| PNG   | ICO    | `conversions/png_to_icon` |
| PNG   | ICNS   | `conversions/png_to_icon` |

## Installation

From the monorepo root, with the venv active:

```bash
python -m pip install -e "packages/image_conversion[dev]"
```

## Usage (as a library)

```python
from pathlib import Path
from image_conversion import PngToIconConverter, ConversionRequest, OutputFormat

converter = PngToIconConverter()
result = converter.convert(
    ConversionRequest(
        input_path=Path("logo.png"),
        output_path=None,       # derived from input stem
        format=OutputFormat.ICO,
        overwrite=False,
    )
)
print(result.output_path)
```

## Running tests

```bash
python -m pytest packages/image_conversion/tests/ -v
```

## Adding a new conversion

1. Create a new module under `src/image_conversion/conversions/<name>/`
2. Implement `validator.py`, `converter.py`, and `formats.py` following the `png_to_icon` pattern
3. Export from `src/image_conversion/__init__.py`
4. Add tests under `tests/`

## Limitations (v0.1.0)

- Single PNG input only
- No batch processing
- ICNS output requires macOS or Pillow with ICNS support compiled in
- Max input size: 50 MP

---

# png-to-icon-converter

CLI application to convert PNG images to ICO (Windows 11) or ICNS (macOS) icon formats.

## Purpose

Thin CLI layer on top of `image_conversion`. Handles user input, output path resolution, and error reporting.

## Installation

From the monorepo root, with the venv active:

```bash
python -m pip install -e packages/image_conversion
python -m pip install -e apps/png_to_icon_converter
```

## Usage

```bash
# Convert to ICO (Windows 11)
png-to-icon convert --input logo.png --format ico

# Convert to ICNS (macOS)
png-to-icon convert --input logo.png --format icns

# Custom output path
png-to-icon convert --input logo.png --output build/app-icon --format ico

# Overwrite existing output
png-to-icon convert --input logo.png --format ico --overwrite

# Verbose output
png-to-icon convert --input logo.png --format icns --verbose
```

## CLI reference

| Flag | Required | Default | Description |
|------|----------|---------|-------------|
| `--input` | ✅ | — | Path to source PNG |
| `--format` | ✅ | — | `ico` or `icns` |
| `--output` | ❌ | derived from input | Output file path |
| `--overwrite` | ❌ | `False` | Allow overwriting existing file |
| `--verbose` | ❌ | `False` | Print conversion details |

## Exit codes

| Code | Meaning |
|------|---------|
| `0` | Success |
| `1` | Conversion error (invalid input, write failure, etc.) |

## Supported icon sizes

**ICO (Windows 11):** 16, 24, 32, 48, 64, 128, 256 px

**ICNS (macOS):** 16, 32, 64, 128, 256, 512, 1024 px

## Limitations (v0.1.0)

- Single PNG input only
- No batch processing
- ICNS output requires Pillow with ICNS support compiled in
