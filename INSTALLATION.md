# Installation and Testing Guide

## Quick Installation

### From PyPI (when published)

```bash
# Basic installation
pip install omam-authkit

# With Django support
pip install omam-authkit[django]

# Development installation
pip install omam-authkit[dev]
```

### From Source (Current)

```bash
# Navigate to the SDK directory
cd /Users/osman/Documents/projects/authkit/omam-authkit-python-sdk

# Create a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install in development mode
pip install -e .

# Or install with development dependencies
pip install -e ".[dev]"

# Or install with Django support
pip install -e ".[django]"
```

## Verify Installation

```bash
# Check if package is installed
pip show omam-authkit

# Test import
python3 -c "from omam_authkit import AuthKitClient; print('✓ Installation successful!')"

# Check version
python3 -c "import omam_authkit; print(f'Version: {omam_authkit.__version__}')"
```

## System Requirements

### Python Version

- **Minimum**: Python 3.8
- **Recommended**: Python 3.11 or 3.12
- **Tested on**: 3.8, 3.9, 3.10, 3.11, 3.12

Check your Python version:
```bash
python3 --version
```

### Operating Systems

- ✅ macOS (tested on macOS 14+)
- ✅ Linux (Ubuntu, Debian, CentOS, etc.)
- ✅ Windows 10/11
- ✅ Docker containers

### Dependencies

Core dependencies (automatically installed):
- `requests>=2.28.0`
- `cryptography>=41.0.0`
- `PyJWT>=2.8.0`

Optional dependencies:
- `Django>=3.2` (for Django integration)

## Installation Options

### Option 1: pip (Standard)

```bash
# Latest stable version
pip install omam-authkit

# Specific version
pip install omam-authkit==0.1.0

# Upgrade to latest
pip install --upgrade omam-authkit
```

### Option 2: poetry

```bash
# Add to project
poetry add omam-authkit

# With Django support
poetry add "omam-authkit[django]"
```

### Option 3: pipenv

```bash
# Add to project
pipenv install omam-authkit

# With Django support
pipenv install "omam-authkit[django]"
```

### Option 4: requirements.txt

Add to your `requirements.txt`:
```
omam-authkit>=0.1.0
# or with Django
omam-authkit[django]>=0.1.0
```

Then install:
```bash
pip install -r requirements.txt
```

### Option 5: Development Installation

For contributing or testing:

```bash
# Clone the repository
git clone https://github.com/yourusername/omam-authkit-python-sdk.git
cd omam-authkit-python-sdk

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in editable mode with dev dependencies
pip install -e ".[dev]"
```

## Testing the Installation

### Basic Test

```python
from omam_authkit import AuthKitClient

# Create a client
client = AuthKitClient(
    client_id="test-id",
    client_secret="test-secret",
    authkit_url="https://auth.example.com"
)

# Test authorization URL generation
auth_url = client.get_authorization_url(
    redirect_uri="http://localhost:8000/callback",
    scopes=["read"]
)

print(f"✓ Authorization URL: {auth_url}")
```

### Django Integration Test

```python
# In Django shell (python manage.py shell)
from omam_authkit.django.utils import get_authkit_client

# This should not raise an error if configured properly
# (requires AUTHKIT_CONFIG in settings)
try:
    client = get_authkit_client()
    print("✓ Django integration working!")
except Exception as e:
    print(f"✗ Django integration error: {e}")
```

### Token Manager Test

```python
from omam_authkit import TokenManager

manager = TokenManager(
    client_id="test-id",
    client_secret="test-secret",
    authkit_url="https://auth.example.com"
)

# Test token expiry check (this should work without real tokens)
print("✓ TokenManager initialized successfully")
```

### Webhook Handler Test

```python
from omam_authkit.webhooks import WebhookHandler

handler = WebhookHandler(secret="test-secret")

# Test with sample payload
payload = b'{"type": "user.login", "user_id": "123"}'
event = handler.verify_and_parse(payload)

print(f"✓ Event type: {event['type']}")
```

## Running the Test Suite

```bash
# Install development dependencies first
pip install -e ".[dev]"

# Run all tests
pytest

# Run with verbose output
pytest -v

# Run with coverage
pytest --cov=omam_authkit --cov-report=html

# Run specific test file
pytest tests/test_client.py

# Run specific test
pytest tests/test_client.py::test_get_authorization_url
```

## Building from Source

### Install Build Tools

```bash
pip install build twine
```

### Build the Package

```bash
# Clean previous builds
make clean
# or manually:
rm -rf build/ dist/ *.egg-info

# Build source distribution and wheel
python3 -m build
# or with make:
make build
```

This creates:
- `dist/omam_authkit-0.1.0.tar.gz` (source distribution)
- `dist/omam_authkit-0.1.0-py3-none-any.whl` (wheel)

### Install from Local Build

```bash
# Install the wheel
pip install dist/omam_authkit-0.1.0-py3-none-any.whl

# Or install the source distribution
pip install dist/omam_authkit-0.1.0.tar.gz
```

## Uninstallation

```bash
# Remove the package
pip uninstall omam-authkit

# Remove with dependencies (use with caution)
pip uninstall omam-authkit requests cryptography PyJWT
```

## Troubleshooting

### Import Error

**Problem**: `ModuleNotFoundError: No module named 'omam_authkit'`

**Solution**:
```bash
# Verify installation
pip list | grep omam

# Reinstall
pip install --force-reinstall omam-authkit
```

### Dependency Conflicts

**Problem**: Dependency version conflicts

**Solution**:
```bash
# Create fresh virtual environment
python3 -m venv fresh_venv
source fresh_venv/bin/activate
pip install omam-authkit
```

### Permission Errors

**Problem**: `Permission denied` when installing

**Solution**:
```bash
# Use --user flag
pip install --user omam-authkit

# Or use virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate
pip install omam-authkit
```

### SSL Certificate Errors

**Problem**: SSL certificate verification failures

**Solution**:
```bash
# Update certificates (macOS)
/Applications/Python\ 3.x/Install\ Certificates.command

# Or upgrade certifi
pip install --upgrade certifi
```

### Build Errors

**Problem**: Errors during `pip install` or build

**Solution**:
```bash
# Update pip, setuptools, and wheel
pip install --upgrade pip setuptools wheel

# Then retry installation
pip install omam-authkit
```

## Platform-Specific Notes

### macOS

```bash
# May need to install Xcode Command Line Tools
xcode-select --install

# Or use Homebrew Python
brew install python3
```

### Windows

```bash
# Use Python launcher
py -m pip install omam-authkit

# Or specify Python version
py -3.11 -m pip install omam-authkit
```

### Linux

```bash
# Ubuntu/Debian - may need python3-pip
sudo apt-get update
sudo apt-get install python3-pip

# CentOS/RHEL
sudo yum install python3-pip
```

### Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
RUN pip install --no-cache-dir omam-authkit

# Copy your app
COPY . .

CMD ["python", "app.py"]
```

## Virtual Environment Setup

### venv (Standard)

```bash
# Create
python3 -m venv venv

# Activate (Unix/macOS)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Deactivate
deactivate
```

### conda

```bash
# Create environment
conda create -n authkit python=3.11

# Activate
conda activate authkit

# Install
pip install omam-authkit
```

### virtualenv

```bash
# Install virtualenv
pip install virtualenv

# Create environment
virtualenv venv

# Activate
source venv/bin/activate
```

## IDE Setup

### VS Code

Add to `.vscode/settings.json`:
```json
{
  "python.linting.enabled": true,
  "python.linting.flake8Enabled": true,
  "python.formatting.provider": "black"
}
```

### PyCharm

1. File → Settings → Project → Python Interpreter
2. Add interpreter → Virtual Environment
3. Select the `venv` directory

## Next Steps

After successful installation:

1. ✅ Read [QUICKSTART.md](QUICKSTART.md) for basic usage
2. ✅ Check [README.md](README.md) for comprehensive documentation
3. ✅ Explore [examples/](examples/) for integration examples
4. ✅ Review [API Reference](README.md#api-reference)

## Getting Help

If you encounter issues:

1. Check [Troubleshooting](#troubleshooting) section above
2. Search [GitHub Issues](https://github.com/yourusername/omam-authkit-python-sdk/issues)
3. Create a new issue with details
4. Email support@omam.com

## Verification Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created and activated
- [ ] Package installed successfully
- [ ] Import test passed
- [ ] Version check passed
- [ ] Dependencies installed
- [ ] Tests running (if dev installation)
- [ ] Examples working

Once all items are checked, you're ready to use OMAM AuthKit Python SDK!
