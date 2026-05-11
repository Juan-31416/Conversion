# Estructura del Monorepo Reorganizado

## Directorio raíz
```
monorepo/
├── README.md
├── .gitignore
├── .editorconfig
├── pyproject.toml           # tooling global (ruff, mypy, pytest)
├── ruff.toml
├── mypy.ini
├── pytest.ini
├── apps/
│   ├── image_scrubber_desktop/
│   │   ├── pyproject.toml
│   │   ├── src/image_scrubber_desktop/
│   │   │   ├── main.py
│   │   │   ├── ui/
│   │   │   │   ├── main_window.py
│   │   │   │   └── styles.qss
│   │   │   ├── services/
│   │   │   │   ├── qt_worker.py
│   │   │   │   └── __init__.py
│   │   │   └── __init__.py
│   │   ├── tests/
│   │   │   └── test_smoke_desktop.py
│   │   └── README.md
│   │
│   ├── image_scrubber_cli/
│   │   ├── pyproject.toml
│   │   ├── src/image_scrubber_cli/
│   │   │   ├── main.py
│   │   │   └── __init__.py
│   │   ├── tests/
│   │   │   └── test_cli.py
│   │   └── README.md
│   │
│   ├── image_scrubber_api/
│   │   ├── pyproject.toml
│   │   ├── src/image_scrubber_api/
│   │   │   ├── main.py       # FastAPI app
│   │   │   ├── api/
│   │   │   │   ├── routes_images.py
│   │   │   │   └── __init__.py
│   │   │   ├── core/
│   │   │   │   ├── config.py
│   │   │   │   └── __init__.py
│   │   │   └── __init__.py
│   │   ├── tests/
│   │   │   └── test_images_endpoint.py
│   │   └── README.md
│   │
│   ├── png_to_icon_converter/     # NUEVA APP
│   │   ├── pyproject.toml
│   │   ├── src/png_to_icon_converter/
│   │   │   ├── main.py
│   │   │   ├── cli/
│   │   │   │   ├── converter_cli.py
│   │   │   │   └── __init__.py
│   │   │   ├── core/
│   │   │   │   ├── image_processor.py
│   │   │   │   ├── icon_generator.py
│   │   │   │   └── __init__.py
│   │   │   └── __init__.py
│   │   ├── tests/
│   │   │   ├── test_converter.py
│   │   │   └── fixtures/
│   │   │       ├── sample.png
│   │   │       └── expected_output.ico
│   │   └── README.md
│   │
│   ├── vuln_scanner_api/      # futuro
│   └── vuln_scanner_worker/   # futuro
│
├── packages/
│   ├── image_scrubber_core/
│   │   ├── pyproject.toml
│   │   ├── src/image_scrubber_core/
│   │   │   ├── metadata/
│   │   │   │   ├── cleaner.py
│   │   │   │   ├── writer.py
│   │   │   │   └── __init__.py
│   │   │   ├── filenames/
│   │   │   │   ├── sanitizer.py
│   │   │   │   └── __init__.py
│   │   │   ├── security/
│   │   │   │   ├── hashing.py
│   │   │   │   └── __init__.py
│   │   │   ├── exceptions.py
│   │   │   └── __init__.py
│   │   └── tests/
│   │       ├── test_cleaner.py
│   │       ├── test_sanitizer.py
│   │       ├── test_hashing.py
│   │       └── __init__.py
│   │
│   ├── core_security/         # futuro, más general
│   ├── image_conversion/      # Nuevo paquete para conversiones de imagen
│   │   ├── pyproject.toml
│   │   ├── src/image_conversion/
│   │   │   ├── png_to_ico/
│   │   │   │   ├── converter.py
│   │   │   │   ├── validator.py
│   │   │   │   └── __init__.py
│   │   │   ├── utils/
│   │   │   │   ├── file_handler.py
│   │   │   │   └── __init__.py
│   │   │   └── __init__.py
│   │   └── tests/
│   │       ├── test_png_to_ico.py
│   │       └── fixtures/
│   │           ├── sample.png
│   │           └── expected_output.ico
│   │
│   ├── integrations/
│   └── observability/
│
├── docs/
│   ├── mkdocs.yml
│   └── docs/
│       ├── index.md
│       ├── image_scrubber/
│       │   ├── overview.md
│       │   ├── cli.md
│       │   ├── desktop.md
│       │   └── api.md
│       ├── png_to_icon_converter/
│       │   ├── overview.md
│       │   └── cli_usage.md
│       └── architecture.md
│
├── infra/
├── ops/
├── scripts/
│   └── dev_setup.sh
└── .github/
    └── workflows/
        ├── ci.yml
        └── cd.yml
```