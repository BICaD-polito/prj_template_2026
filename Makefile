# ─────────────────────────────────────────────
# Makefile — Common project commands
# ─────────────────────────────────────────────

.PHONY: help install install-dev lint test train inference docker-build docker-train clean

CONFIG ?= config/local.yaml

help:  ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

# ── Environment ───────────────────────────────
install:  ## Install production dependencies
	pip install -r requirements-prod.txt

install-dev:  ## Install development dependencies
	pip install -r requirements-dev.txt

# ── Code quality ──────────────────────────────
lint:  ## Run linters (black, isort, flake8)
	black .
	isort .
	flake8 src/ entrypoint/ tests/ --max-line-length=100

# ── Tests ─────────────────────────────────────
test:  ## Run the test suite
	pytest tests/ -v --tb=short

test-cov:  ## Run tests with coverage report
	pytest tests/ -v --cov=src --cov-report=term-missing --cov-report=xml

# ── ML workflows ──────────────────────────────
train:  ## Run the training pipeline
	python entrypoint/train.py --config $(CONFIG)

inference:  ## Run inference (INPUT= required)
	python entrypoint/inference.py --config $(CONFIG) --input $(INPUT)

# ── Docker ────────────────────────────────────
docker-build:  ## Build the Docker image
	docker build -t ml-project .

docker-train:  ## Run training inside Docker
	docker-compose run train

# ── Housekeeping ──────────────────────────────
clean:  ## Remove compiled Python files and caches
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -name "*.egg-info" -exec rm -rf {} +
