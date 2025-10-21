"""
Tests for AuthKitClient
"""

import pytest
from unittest.mock import Mock, patch
from omam_authkit import AuthKitClient
from omam_authkit.exceptions import AuthenticationError, APIError


@pytest.fixture
def client():
    """Create a test client"""
    return AuthKitClient(
        client_id="test-client-id",
        client_secret="test-client-secret",
        authkit_url="https://auth.example.com",
    )


def test_client_initialization(client):
    """Test client initialization"""
    assert client.client_id == "test-client-id"
    assert client.client_secret == "test-client-secret"
    assert client.authkit_url == "https://auth.example.com"
    assert client.timeout == 30
    assert client.retry_attempts == 3


def test_get_authorization_url(client):
    """Test authorization URL generation"""
    url = client.get_authorization_url(
        redirect_uri="http://localhost:8000/callback",
        scopes=["read", "write"],
        state="test-state",
    )

    assert "https://auth.example.com/oauth/authorize/" in url
    assert "client_id=test-client-id" in url
    assert "response_type=code" in url
    assert "redirect_uri=http%3A%2F%2Flocalhost%3A8000%2Fcallback" in url
    assert "scope=read+write" in url
    assert "state=test-state" in url


def test_get_authorization_url_default_scope(client):
    """Test authorization URL with default scope"""
    url = client.get_authorization_url(
        redirect_uri="http://localhost:8000/callback"
    )

    assert "scope=read" in url


@patch("omam_authkit.client.requests.Session.post")
def test_exchange_code_for_tokens_success(mock_post, client):
    """Test successful token exchange"""
    mock_response = Mock()
    mock_response.json.return_value = {
        "access_token": "test-access-token",
        "refresh_token": "test-refresh-token",
        "token_type": "Bearer",
        "expires_in": 3600,
    }
    mock_response.raise_for_status.return_value = None
    mock_post.return_value = mock_response

    tokens = client.exchange_code_for_tokens(
        code="test-code", redirect_uri="http://localhost:8000/callback"
    )

    assert tokens["access_token"] == "test-access-token"
    assert tokens["refresh_token"] == "test-refresh-token"
    assert tokens["token_type"] == "Bearer"

    mock_post.assert_called_once()


@patch("omam_authkit.client.requests.Session.post")
def test_exchange_code_for_tokens_auth_error(mock_post, client):
    """Test token exchange with authentication error"""
    from requests.exceptions import HTTPError

    mock_response = Mock()
    mock_response.status_code = 401
    mock_response.text = "Invalid client credentials"
    mock_post.side_effect = HTTPError(response=mock_response)

    with pytest.raises(AuthenticationError):
        client.exchange_code_for_tokens(
            code="test-code", redirect_uri="http://localhost:8000/callback"
        )


@patch("omam_authkit.client.requests.Session.post")
def test_refresh_access_token_success(mock_post, client):
    """Test successful token refresh"""
    mock_response = Mock()
    mock_response.json.return_value = {
        "access_token": "new-access-token",
        "refresh_token": "new-refresh-token",
        "token_type": "Bearer",
        "expires_in": 3600,
    }
    mock_response.raise_for_status.return_value = None
    mock_post.return_value = mock_response

    tokens = client.refresh_access_token(refresh_token="test-refresh-token")

    assert tokens["access_token"] == "new-access-token"


@patch("omam_authkit.client.requests.Session.get")
def test_get_user_info_success(mock_get, client):
    """Test successful user info retrieval"""
    mock_response = Mock()
    mock_response.json.return_value = {
        "id": "user-123",
        "email": "test@example.com",
        "first_name": "Test",
        "last_name": "User",
    }
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    user_info = client.get_user_info(access_token="test-token")

    assert user_info["email"] == "test@example.com"
    assert user_info["id"] == "user-123"


@patch("omam_authkit.client.requests.Session.post")
def test_register_user_success(mock_post, client):
    """Test successful user registration"""
    mock_response = Mock()
    mock_response.json.return_value = {
        "id": "user-123",
        "email": "newuser@example.com",
        "first_name": "New",
        "last_name": "User",
    }
    mock_response.raise_for_status.return_value = None
    mock_post.return_value = mock_response

    user = client.register_user(
        email="newuser@example.com",
        password="password123",
        password_confirm="password123",
        first_name="New",
        last_name="User",
    )

    assert user["email"] == "newuser@example.com"


def test_context_manager(client):
    """Test context manager usage"""
    with AuthKitClient(
        client_id="test", client_secret="test", authkit_url="https://test.com"
    ) as c:
        assert c.client_id == "test"
    # Client should be closed after context
