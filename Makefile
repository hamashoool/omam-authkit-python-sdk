.PHONY: install test lint format clean build publish

# Install package in development mode
install:
	pip install -e ".[dev]"

# Run tests
test:
	pytest

# Run tests with coverage
test-cov:
	pytest --cov=omam_authkit --cov-report=html --cov-report=term

# Lint code
lint:
	flake8 omam_authkit tests
	mypy omam_authkit

# Format code
format:
	black omam_authkit tests examples

# Clean build artifacts
clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf htmlcov/
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

# Build package
build: clean
	python -m build

# Publish to PyPI (test)
publish-test: build
	python -m twine upload --repository testpypi dist/*

# Publish to PyPI (production)
publish: build
	python -m twine upload dist/*

# Install build tools
install-tools:
	pip install build twine

# Run all checks
check: lint test

# Help
help:
	@echo "Available commands:"
	@echo "  make install        - Install package in development mode"
	@echo "  make test          - Run tests"
	@echo "  make test-cov      - Run tests with coverage"
	@echo "  make lint          - Run linters"
	@echo "  make format        - Format code with black"
	@echo "  make clean         - Clean build artifacts"
	@echo "  make build         - Build package"
	@echo "  make publish-test  - Publish to TestPyPI"
	@echo "  make publish       - Publish to PyPI"
	@echo "  make check         - Run linters and tests"
