.PHONY: install lint type-check test test-pkg test-app coverage clean

PYTHON  := python
PKG     := packages/image_conversion
APP     := apps/png_to_icon_converter

# ── Setup ──────────────────────────────────────────────────────────────────
install:
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install -e ".[dev]"
	$(PYTHON) -m pip install -e "$(PKG)[dev]"
	$(PYTHON) -m pip install -e "$(APP)[dev]"

# ── Quality ────────────────────────────────────────────────────────────────
lint:
	$(PYTHON) -m ruff check $(PKG)/src $(APP)/src

lint-fix:
	$(PYTHON) -m ruff check --fix $(PKG)/src $(APP)/src

type-check:
	$(PYTHON) -m mypy $(PKG)/src $(APP)/src

# ── Tests ──────────────────────────────────────────────────────────────────
test:
	$(PYTHON) -m pytest $(PKG)/tests $(APP)/tests -v

test-pkg:
	$(PYTHON) -m pytest $(PKG)/tests -v

test-app:
	$(PYTHON) -m pytest $(APP)/tests -v

coverage:
	$(PYTHON) -m pytest $(PKG)/tests $(APP)/tests \
		--cov=$(PKG)/src --cov=$(APP)/src \
		--cov-report=term-missing \
		--cov-report=html:htmlcov

# ── Cleanup ────────────────────────────────────────────────────────────────
clean:
	find . -type d -name "__pycache__"  -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".mypy_cache"  -exec rm -rf {} +
	find . -type d -name ".ruff_cache"  -exec rm -rf {} +
	find . -type d -name "*.egg-info"   -exec rm -rf {} +
	find . -type d -name "htmlcov"      -exec rm -rf {} +