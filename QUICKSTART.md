# Quick Start Guide

Get started with OMAM AuthKit Python SDK in 5 minutes!

## Installation

```bash
pip install omam-authkit
```

## Basic Usage

### 1. Initialize the Client

```python
from omam_authkit import AuthKitClient

client = AuthKitClient(
    client_id="your-client-id",
    client_secret="your-client-secret",
    authkit_url="https://auth.yourdomain.com"
)
```

### 2. OAuth Flow

```python
# Step 1: Redirect user to authorization URL
auth_url = client.get_authorization_url(
    redirect_uri="http://localhost:8000/callback",
    scopes=["read", "write"]
)
print(f"Visit: {auth_url}")

# Step 2: User authorizes and is redirected back with code
# Get the code from the callback URL

# Step 3: Exchange code for tokens
tokens = client.exchange_code_for_tokens(
    code="authorization_code_from_callback",
    redirect_uri="http://localhost:8000/callback"
)

# Step 4: Get user information
user_info = client.get_user_info(tokens["access_token"])
print(f"Hello, {user_info['email']}!")
```

## Framework Integration

### Django

**settings.py:**
```python
INSTALLED_APPS = ['omam_authkit.django', ...]

MIDDLEWARE = ['omam_authkit.django.middleware.AuthKitMiddleware', ...]

AUTHKIT_CONFIG = {
    'CLIENT_ID': 'your-client-id',
    'CLIENT_SECRET': 'your-client-secret',
    'AUTHKIT_URL': 'https://auth.yourdomain.com',
    'REDIRECT_URI': 'http://localhost:8000/auth/callback'
}
```

**urls.py:**
```python
urlpatterns = [
    path('auth/', include('omam_authkit.django.urls')),
]
```

**views.py:**
```python
from omam_authkit.django.decorators import authkit_required
from omam_authkit.django.utils import get_current_user

@authkit_required
def dashboard(request):
    user = get_current_user(request)
    return render(request, 'dashboard.html', {'user': user})
```

### Flask

```python
from flask import Flask, redirect, session
from omam_authkit import AuthKitClient

app = Flask(__name__)
client = AuthKitClient(...)

@app.route('/login')
def login():
    return redirect(client.get_authorization_url(...))

@app.route('/callback')
def callback():
    tokens = client.exchange_code_for_tokens(...)
    session['access_token'] = tokens['access_token']
    return redirect('/dashboard')
```

### FastAPI

```python
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer
from omam_authkit import AuthKitClient

app = FastAPI()
client = AuthKitClient(...)
security = HTTPBearer()

def verify_token(credentials = Depends(security)):
    return client.get_user_info(credentials.credentials)

@app.get("/protected")
def protected(user = Depends(verify_token)):
    return {"message": f"Hello {user['email']}"}
```

## Token Management

```python
from omam_authkit import TokenManager

manager = TokenManager(
    client_id="your-client-id",
    client_secret="your-client-secret",
    authkit_url="https://auth.yourdomain.com"
)

# Auto-refresh if needed
token = manager.get_valid_token(refresh_token)

# Check expiry
if manager.is_token_expired(access_token):
    token = manager.get_valid_token(refresh_token)
```

## Secure Storage

```python
from omam_authkit.storage import SecureTokenStorage

storage = SecureTokenStorage(encryption_key="secret-key")

# Store tokens
storage.store_tokens("user_123", tokens)

# Retrieve tokens
tokens = storage.get_tokens("user_123")
```

## Webhooks

```python
from omam_authkit.webhooks import WebhookHandler

webhook = WebhookHandler(secret="webhook-secret")

# In your webhook endpoint
event = webhook.verify_and_parse(request_body, signature)

if event['type'] == 'user.login':
    print(f"User {event['user_id']} logged in")
```

## Common Patterns

### Protected API Endpoint

```python
def protected_endpoint(request):
    auth_header = request.headers.get('Authorization', '')

    if not auth_header.startswith('Bearer '):
        return error_response(401, "No token")

    token = auth_header[7:]

    try:
        user = client.get_user_info(token)
        return success_response(user)
    except:
        return error_response(401, "Invalid token")
```

### Token Refresh

```python
def get_user_with_refresh(access_token, refresh_token):
    try:
        return client.get_user_info(access_token)
    except InvalidTokenError:
        # Token expired, refresh it
        new_tokens = client.refresh_access_token(refresh_token)
        return client.get_user_info(new_tokens['access_token'])
```

### User Registration

```python
new_user = client.register_user(
    email="user@example.com",
    password="secure_password",
    password_confirm="secure_password",
    first_name="John",
    last_name="Doe"
)
```

## Environment Variables

Create a `.env` file:

```env
AUTHKIT_CLIENT_ID=your-client-id
AUTHKIT_CLIENT_SECRET=your-client-secret
AUTHKIT_URL=https://auth.yourdomain.com
AUTHKIT_REDIRECT_URI=http://localhost:8000/callback
```

Load in your app:

```python
import os
from dotenv import load_dotenv

load_dotenv()

client = AuthKitClient(
    client_id=os.getenv('AUTHKIT_CLIENT_ID'),
    client_secret=os.getenv('AUTHKIT_CLIENT_SECRET'),
    authkit_url=os.getenv('AUTHKIT_URL')
)
```

## Error Handling

```python
from omam_authkit.exceptions import (
    AuthKitError,
    AuthenticationError,
    TokenExpiredError,
    InvalidTokenError,
    APIError
)

try:
    tokens = client.exchange_code_for_tokens(code, redirect_uri)
except AuthenticationError as e:
    print(f"Auth failed: {e}")
except APIError as e:
    print(f"API error: {e.status_code} - {e.response}")
except AuthKitError as e:
    print(f"General error: {e}")
```

## Next Steps

- Read the [full documentation](README.md)
- Check out [examples](./examples/)
- Review [best practices](README.md#best-practices)
- See [API reference](README.md#api-reference)

## Need Help?

- [GitHub Issues](https://github.com/yourusername/omam-authkit-python-sdk/issues)
- [Documentation](https://docs.omam.com)
- Email: support@omam.com
