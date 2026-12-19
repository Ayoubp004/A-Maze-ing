.DEFAULT_GOAL := run

PYTHON := .venv/bin/python
MAIN = a_maze_ing.py
CONFIG = config.txt
FLAKE8_EXCLUDES := --extend-exclude=.venv,build,dist
MYPY_EXCLUDES := --exclude '^(\.venv|build|dist)/'

install:
	uv venv --allow-existing .venv
	uv pip install --python $(PYTHON) -r requirements.txt

run:
	$(PYTHON) $(MAIN) $(CONFIG)

debug:
	$(PYTHON) -m pdb $(MAIN) $(CONFIG)

clean:
	find . -type d -name "__pycache__" -not -path "./.venv/*" -prune -exec rm -rf {} +
	rm -rf .mypy_cache build dist mazegen.egg-info

lint:
	$(PYTHON) -m flake8 . $(FLAKE8_EXCLUDES)
	$(PYTHON) -m mypy . $(MYPY_EXCLUDES) --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	$(PYTHON) -m flake8 . $(FLAKE8_EXCLUDES)
	$(PYTHON) -m mypy . $(MYPY_EXCLUDES) --strict

build:
	$(PYTHON) -m build --installer uv --wheel --outdir .

.PHONY: run install debug clean lint lint-strict build
