# Contributing to OMAM AuthKit Python SDK

Thank you for your interest in contributing to the OMAM AuthKit Python SDK! This document provides guidelines and instructions for contributing.

## Code of Conduct

Please be respectful and constructive in all interactions with the project.

## Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- pip or poetry for dependency management

### Development Setup

1. **Fork and Clone**
   ```bash
   git clone https://github.com/yourusername/omam-authkit-python-sdk.git
   cd omam-authkit-python-sdk
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Development Dependencies**
   ```bash
   make install
   # Or manually:
   pip install -e ".[dev]"
   ```

4. **Verify Installation**
   ```bash
   python -c "from omam_authkit import AuthKitClient; print('Success!')"
   ```

## Development Workflow

### 1. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Branch naming conventions:
- `feature/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation changes
- `refactor/` - Code refactoring
- `test/` - Test additions or changes

### 2. Make Your Changes

- Write clean, readable code
- Follow PEP 8 style guidelines
- Add type hints to all functions
- Update docstrings for any changed functions
- Add tests for new functionality

### 3. Format and Lint

```bash
# Format code with Black
make format

# Run linters
make lint

# Fix common issues
black omam_authkit tests examples
flake8 omam_authkit tests
mypy omam_authkit
```

### 4. Run Tests

```bash
# Run all tests
make test

# Run with coverage
make test-cov

# Run specific test file
pytest tests/test_client.py

# Run specific test
pytest tests/test_client.py::test_get_authorization_url
```

### 5. Commit Your Changes

```bash
git add .
git commit -m "feat: add user profile update method"
```

Commit message format:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes (formatting, etc.)
- `refactor:` - Code refactoring
- `test:` - Test additions or changes
- `chore:` - Maintenance tasks

### 6. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub.

## Code Style

### Python Style Guide

We follow PEP 8 with these specific guidelines:

```python
# Import order: stdlib, third-party, local
import os
import sys

import requests
from cryptography.fernet import Fernet

from omam_authkit.exceptions import AuthKitError


# Class names: PascalCase
class AuthKitClient:
    """Client for OMAM AuthKit OAuth 2.0 provider."""

    # Method names: snake_case
    def get_user_info(self, access_token: str) -> Dict[str, Any]:
        """
        Get user information.

        Args:
            access_token: Valid access token

        Returns:
            User information dictionary

        Raises:
            InvalidTokenError: If token is invalid
        """
        pass


# Constants: UPPER_SNAKE_CASE
DEFAULT_TIMEOUT = 30
MAX_RETRIES = 3
```

### Type Hints

Always use type hints:

```python
from typing import Dict, List, Optional, Any

def get_tokens(
    self,
    code: str,
    redirect_uri: str
) -> Dict[str, Any]:
    pass

def find_user(user_id: str) -> Optional[Dict[str, Any]]:
    pass
```

### Docstrings

Use Google-style docstrings:

```python
def exchange_code_for_tokens(self, code: str, redirect_uri: str) -> Dict[str, Any]:
    """
    Exchange authorization code for tokens.

    Args:
        code: Authorization code from OAuth callback
        redirect_uri: Redirect URI used in authorization request

    Returns:
        Dictionary containing access_token, refresh_token, expires_in, etc.

    Raises:
        AuthenticationError: If token exchange fails
        APIError: If API request fails

    Example:
        >>> tokens = client.exchange_code_for_tokens("auth_code", "http://localhost/callback")
        >>> print(tokens['access_token'])
    """
    pass
```

## Testing Guidelines

### Writing Tests

1. **Use pytest fixtures**
   ```python
   @pytest.fixture
   def client():
       return AuthKitClient(
           client_id="test-id",
           client_secret="test-secret",
           authkit_url="https://test.com"
       )
   ```

2. **Mock external calls**
   ```python
   @patch("omam_authkit.client.requests.Session.post")
   def test_exchange_tokens(mock_post, client):
       mock_response = Mock()
       mock_response.json.return_value = {"access_token": "test"}
       mock_post.return_value = mock_response

       tokens = client.exchange_code_for_tokens("code", "uri")
       assert tokens["access_token"] == "test"
   ```

3. **Test edge cases**
   ```python
   def test_invalid_token(client):
       with pytest.raises(InvalidTokenError):
           client.get_user_info("invalid_token")
   ```

### Test Coverage

- Aim for >80% code coverage
- Test both success and failure cases
- Test edge cases and error handling
- Test with different Python versions (3.8, 3.9, 3.10, 3.11, 3.12)

## Adding New Features

### 1. Core Client Features

Add new methods to `omam_authkit/client.py`:

```python
def new_feature(self, param: str) -> Dict[str, Any]:
    """
    Description of the new feature.

    Args:
        param: Description

    Returns:
        Description
    """
    endpoint = urljoin(self.authkit_url, "/api/new-endpoint/")
    response = self._session.get(endpoint)
    return response.json()
```

### 2. Django Integration Features

Add to appropriate file in `omam_authkit/django/`:

- Middleware: `middleware.py`
- Decorators: `decorators.py`
- Utilities: `utils.py`
- Views: `views.py`

### 3. Storage Features

Add to `omam_authkit/storage/`:

```python
class NewStorage:
    """New storage backend."""

    def store(self, key: str, value: Any) -> None:
        pass
```

### 4. Update Documentation

- Add to README.md
- Add examples to examples/
- Update CHANGELOG.md
- Add tests

## Documentation

### README Updates

Update README.md when:
- Adding new features
- Changing API
- Adding new dependencies
- Changing installation instructions

### API Documentation

Keep docstrings up to date:
- Class descriptions
- Method signatures
- Parameter descriptions
- Return value descriptions
- Exception documentation
- Usage examples

### Examples

Add examples to `examples/` directory:
- Complete, runnable code
- Comments explaining key points
- Error handling
- Real-world usage patterns

## Release Process

### Version Bumping

1. Update version in:
   - `setup.py`
   - `pyproject.toml`
   - `omam_authkit/__init__.py`

2. Update CHANGELOG.md:
   ```markdown
   ## [0.2.0] - 2025-XX-XX

   ### Added
   - New feature X

   ### Changed
   - Updated Y

   ### Fixed
   - Bug Z
   ```

3. Commit changes:
   ```bash
   git commit -am "Release v0.2.0"
   git tag v0.2.0
   ```

### Publishing Checklist

- [ ] All tests passing
- [ ] Code formatted and linted
- [ ] Documentation updated
- [ ] CHANGELOG.md updated
- [ ] Version bumped
- [ ] Git tag created
- [ ] Tested on TestPyPI
- [ ] Published to PyPI

See [PUBLISHING.md](PUBLISHING.md) for detailed instructions.

## Common Tasks

### Adding a Dependency

1. Add to `setup.py`:
   ```python
   install_requires=[
       "requests>=2.28.0",
       "new-package>=1.0.0",
   ]
   ```

2. Add to `pyproject.toml`:
   ```toml
   dependencies = [
       "requests>=2.28.0",
       "new-package>=1.0.0",
   ]
   ```

3. Update `requirements.txt`

### Adding Tests

1. Create test file in `tests/`:
   ```python
   # tests/test_new_feature.py
   import pytest
   from omam_authkit import NewFeature

   def test_new_feature():
       assert True
   ```

2. Run tests:
   ```bash
   pytest tests/test_new_feature.py
   ```

### Debugging

Use pytest debugging:
```bash
# Run with verbose output
pytest -v

# Run with print statements
pytest -s

# Run with debugger
pytest --pdb

# Run specific test with debugging
pytest tests/test_client.py::test_name -v -s
```

## Questions?

- Open an issue on GitHub
- Email: support@omam.com
- Check existing documentation

## Thank You!

Your contributions make this project better for everyone. Thank you for taking the time to contribute!
