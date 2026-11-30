NAME = pac_man

VENV_NAME = .venv
VENV_BIN = $(VENV_NAME)/bin
PYTHON = $(VENV_BIN)/python

MAZE_ZIP = mazegenerator-00001.zip
MAZE_WHEEL = mazegenerator-2.1.0-py3-none-any.whl
MAZE_DIR = mazegen
MAZE_SRC = $(MAZE_DIR)/mazegenerator/__init__.py
MAIN_SCRIPT = pacman.py
CONFIG = config.json
STAMP = $(VENV_NAME)/.installed

MYPY_FLAGS = --warn-return-any --warn-unused-ignores --ignore-missing-imports \
	--disallow-untyped-defs --check-untyped-defs

all: install

ensure-uv:
	@command -v uv >/dev/null 2>&1 || { \
		echo "uv not found. Installing via pip..."; \
		pip install uv || python3 -m pip install uv; \
	}

$(VENV_NAME): | ensure-uv
	uv venv

$(MAZE_WHEEL): $(MAZE_ZIP)
	unzip -o $(MAZE_ZIP)

$(MAZE_SRC): $(MAZE_WHEEL)
	unzip -o $(MAZE_WHEEL) -d 'src/preprocessors'/$(MAZE_DIR)

$(STAMP): $(VENV_NAME) $(MAZE_WHEEL) $(MAZE_SRC)
	uv pip install flake8 mypy pygame pre-commit pydantic pytest pytest-mock
	uv pip install $(MAZE_WHEEL)
	uv pip install -e .
	$(VENV_BIN)/pre-commit install
	touch $@

install: $(STAMP)

run: $(STAMP)
	$(PYTHON) $(MAIN_SCRIPT) $(CONFIG)

debug: $(STAMP)
	$(PYTHON) -m pdb $(MAIN_SCRIPT) $(CONFIG)

lint: install
	$(VENV_BIN)/flake8 .
	$(VENV_BIN)/mypy . $(MYPY_FLAGS)

lint-strict: install
	$(VENV_BIN)/flake8 .
	$(VENV_BIN)/mypy . --strict

clean:
	rm -rf $(VENV_NAME)
	rm -rf $(MAZE_WHEEL)
	rm -rf 'preprocessors'/$(MAZE_DIR)
	rm -rf __pycache__ */__pycache__ */*/__pycache__
	rm -rf .mypy_cache */.mypy_cache */*/.mypy_cache
	rm -rf .pytest_cache */.pytest_cache */*/.pytest_cache
	rm -rf build dist *.egg-info
	rm -f uv.lock
	rm -rf build dist pacman.spec pacman-linux.tar.gz

package: $(STAMP)
	uv run --with pyinstaller pyinstaller \
		--onefile --windowed --paths src \
		--add-data "PressStart2P-Regular.ttf:." \
		--add-data "config.json:." \
	pacman.py
	tar -czvf pacman-linux.tar.gz -C dist pacman



.PHONY: all ensure-uv install run debug lint lint-strict clean package
