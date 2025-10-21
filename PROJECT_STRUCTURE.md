# Project Structure

```
omam-authkit-python-sdk/
├── omam_authkit/                   # Main package directory
│   ├── __init__.py                 # Package initialization and exports
│   ├── client.py                   # Core AuthKitClient class
│   ├── token_manager.py            # Token refresh and validation
│   ├── exceptions.py               # Custom exception classes
│   │
│   ├── django/                     # Django integration
│   │   ├── __init__.py
│   │   ├── middleware.py           # AuthKit middleware
│   │   ├── decorators.py           # @authkit_required decorator
│   │   ├── utils.py                # Utility functions
│   │   ├── views.py                # Login/callback/logout views
│   │   └── urls.py                 # URL patterns
│   │
│   ├── storage/                    # Token storage
│   │   ├── __init__.py
│   │   └── secure_storage.py       # Encrypted token storage
│   │
│   └── webhooks/                   # Webhook handling
│       ├── __init__.py
│       └── handler.py              # Webhook verification
│
├── tests/                          # Test suite
│   ├── __init__.py
│   ├── test_client.py              # Client tests
│   └── test_webhooks.py            # Webhook tests
│
├── examples/                       # Integration examples
│   ├── django_example.py           # Django integration example
│   ├── flask_example.py            # Flask integration example
│   └── fastapi_example.py          # FastAPI integration example
│
├── setup.py                        # Package setup configuration
├── pyproject.toml                  # Modern Python project config
├── requirements.txt                # Core dependencies
├── requirements-dev.txt            # Development dependencies
├── MANIFEST.in                     # Package manifest
├── Makefile                        # Build and test commands
│
├── README.md                       # Main documentation
├── QUICKSTART.md                   # Quick start guide
├── CHANGELOG.md                    # Version history
├── PUBLISHING.md                   # PyPI publishing guide
├── LICENSE                         # MIT License
├── .gitignore                      # Git ignore rules
└── PROJECT_STRUCTURE.md            # This file
```

## Module Overview

### Core Modules

#### `omam_authkit/client.py`
- `AuthKitClient` - Main client class for OAuth 2.0 operations
- Methods:
  - `get_authorization_url()` - Generate OAuth authorization URL
  - `exchange_code_for_tokens()` - Exchange auth code for tokens
  - `refresh_access_token()` - Refresh expired access token
  - `get_user_info()` - Get user information
  - `revoke_token()` - Revoke access/refresh token
  - `introspect_token()` - Get token metadata
  - `register_user()` - Create new user account

#### `omam_authkit/token_manager.py`
- `TokenManager` - Automatic token refresh and validation
- Methods:
  - `get_valid_token()` - Get valid token (auto-refresh if needed)
  - `is_token_expired()` - Check if token is expired
  - `get_token_expiry()` - Get token expiration datetime
  - `validate_token()` - Validate token via introspection

#### `omam_authkit/exceptions.py`
- `AuthKitError` - Base exception
- `AuthenticationError` - Authentication failures
- `TokenExpiredError` - Token expiration
- `InvalidTokenError` - Invalid token
- `APIError` - API request failures

### Storage Module

#### `omam_authkit/storage/secure_storage.py`
- `SecureTokenStorage` - Encrypted token storage
- Methods:
  - `store_tokens()` - Store tokens for user
  - `get_tokens()` - Retrieve tokens for user
  - `delete_tokens()` - Delete tokens for user
  - `update_access_token()` - Update access token only
  - `clear_all()` - Clear all stored tokens

### Webhook Module

#### `omam_authkit/webhooks/handler.py`
- `WebhookHandler` - Webhook signature verification
- Methods:
  - `verify_and_parse()` - Verify signature and parse payload
  - `verify_signature()` - Verify webhook signature
  - `construct_event()` - Construct verified event (Stripe-style)
  - `get_event_type()` - Get event type from payload
  - `get_user_id()` - Get user ID from payload
  - `is_user_event()` - Check if event is user-related

### Django Integration

#### `omam_authkit/django/middleware.py`
- `AuthKitMiddleware` - Add user info to request

#### `omam_authkit/django/decorators.py`
- `@authkit_required` - Require authentication
- `@authkit_optional` - Optional authentication

#### `omam_authkit/django/utils.py`
- `get_current_user()` - Get authenticated user
- `is_authenticated()` - Check authentication status
- `get_authkit_client()` - Get configured client
- `get_authorization_url()` - Generate auth URL

#### `omam_authkit/django/views.py`
- `login_view` - Initiate OAuth flow
- `callback_view` - Handle OAuth callback
- `logout_view` - Log out user

#### `omam_authkit/django/urls.py`
- URL patterns for OAuth flow

## File Sizes

```
client.py           ~10 KB   - Core OAuth client
token_manager.py    ~5 KB    - Token management
exceptions.py       ~1 KB    - Exception classes
secure_storage.py   ~5 KB    - Encrypted storage
handler.py          ~3 KB    - Webhook handling
middleware.py       ~3 KB    - Django middleware
decorators.py       ~2 KB    - Django decorators
utils.py            ~2 KB    - Django utilities
views.py            ~3 KB    - Django views
```

## Dependencies

### Core Dependencies
- `requests>=2.28.0` - HTTP client
- `cryptography>=41.0.0` - Encryption for token storage
- `PyJWT>=2.8.0` - JWT token parsing

### Optional Dependencies
- `Django>=3.2` - Django integration (install with `pip install omam-authkit[django]`)

### Development Dependencies
- `pytest>=7.0.0` - Testing framework
- `pytest-cov>=4.0.0` - Coverage reporting
- `black>=23.0.0` - Code formatting
- `flake8>=6.0.0` - Linting
- `mypy>=1.0.0` - Type checking
- `build>=0.10.0` - Package building
- `twine>=4.0.0` - PyPI uploading

## Testing

Tests are organized by module:
- `test_client.py` - Tests for AuthKitClient
- `test_webhooks.py` - Tests for WebhookHandler
- More tests can be added for:
  - `test_token_manager.py`
  - `test_storage.py`
  - `test_django.py`

## Build Artifacts

When building the package, the following directories are created:
- `build/` - Build files (ignored by git)
- `dist/` - Distribution files (ignored by git)
- `*.egg-info` - Package metadata (ignored by git)
- `htmlcov/` - Coverage reports (ignored by git)
- `.pytest_cache/` - Pytest cache (ignored by git)

## Installation Locations

When installed, the package is placed in:
- Development: `site-packages/omam_authkit/` (editable mode with `pip install -e .`)
- Production: `site-packages/omam_authkit/` (normal installation)

## Configuration Files

### `setup.py`
- Legacy setuptools configuration
- Defines package metadata and dependencies
- Used by `pip install`

### `pyproject.toml`
- Modern Python project configuration
- PEP 517/518 compliant
- Includes build system requirements
- Tool configurations (black, pytest, mypy)

### `MANIFEST.in`
- Specifies which files to include in source distribution
- Includes README, LICENSE, examples
- Excludes tests and build artifacts

### `Makefile`
- Convenient commands for development
- `make install`, `make test`, `make build`, etc.

## Usage Patterns

### Direct Import
```python
from omam_authkit import AuthKitClient, TokenManager
```

### Django Import
```python
from omam_authkit.django import AuthKitMiddleware, authkit_required
from omam_authkit.django.utils import get_current_user
```

### Storage Import
```python
from omam_authkit.storage import SecureTokenStorage
```

### Webhook Import
```python
from omam_authkit.webhooks import WebhookHandler
```

## Development Workflow

1. **Setup**: `make install` or `pip install -e ".[dev]"`
2. **Code**: Edit files in `omam_authkit/`
3. **Format**: `make format` or `black .`
4. **Lint**: `make lint` or `flake8 .`
5. **Test**: `make test` or `pytest`
6. **Build**: `make build` or `python -m build`
7. **Publish**: `make publish` or `twine upload dist/*`

## Version Management

Version is defined in three places (keep in sync):
1. `setup.py` - line 8
2. `pyproject.toml` - line 9
3. `omam_authkit/__init__.py` - `__version__` variable

## API Endpoints Used

The SDK interacts with these AuthKit endpoints:
- `/oauth/authorize/` - Authorization endpoint
- `/oauth/token/` - Token exchange endpoint
- `/oauth/introspect/` - Token introspection
- `/oauth/revoke_token/` - Token revocation
- `/api/auth/userinfo/` - User information
- `/api/auth/register/` - User registration
