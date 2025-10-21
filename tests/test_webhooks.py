"""
Tests for WebhookHandler
"""

import pytest
import json
import hmac
import hashlib
from omam_authkit.webhooks import WebhookHandler
from omam_authkit.exceptions import AuthKitError


@pytest.fixture
def webhook_handler():
    """Create a test webhook handler"""
    return WebhookHandler(secret="test-webhook-secret")


def test_verify_signature_valid(webhook_handler):
    """Test signature verification with valid signature"""
    payload = b'{"type": "user.login", "user_id": "123"}'
    signature = hmac.new(
        b"test-webhook-secret", payload, hashlib.sha256
    ).hexdigest()

    assert webhook_handler.verify_signature(payload, signature) is True


def test_verify_signature_invalid(webhook_handler):
    """Test signature verification with invalid signature"""
    payload = b'{"type": "user.login", "user_id": "123"}'
    signature = "invalid-signature"

    assert webhook_handler.verify_signature(payload, signature) is False


def test_verify_signature_with_timestamp(webhook_handler):
    """Test signature verification with timestamp"""
    payload = b'{"type": "user.login", "user_id": "123"}'
    timestamp = "1234567890"
    signed_payload = f"{timestamp}.{payload.decode()}".encode()
    signature = hmac.new(
        b"test-webhook-secret", signed_payload, hashlib.sha256
    ).hexdigest()

    assert (
        webhook_handler.verify_signature(payload, signature, timestamp) is True
    )


def test_verify_and_parse_success(webhook_handler):
    """Test successful webhook verification and parsing"""
    payload = b'{"type": "user.login", "user_id": "123"}'
    signature = hmac.new(
        b"test-webhook-secret", payload, hashlib.sha256
    ).hexdigest()

    event = webhook_handler.verify_and_parse(payload, signature)

    assert event["type"] == "user.login"
    assert event["user_id"] == "123"


def test_verify_and_parse_invalid_signature(webhook_handler):
    """Test webhook parsing with invalid signature"""
    payload = b'{"type": "user.login", "user_id": "123"}'

    with pytest.raises(AuthKitError, match="Invalid webhook signature"):
        webhook_handler.verify_and_parse(payload, "invalid-signature")


def test_verify_and_parse_invalid_json(webhook_handler):
    """Test webhook parsing with invalid JSON"""
    payload = b"not valid json"

    with pytest.raises(AuthKitError, match="Invalid webhook payload"):
        webhook_handler.verify_and_parse(payload)


def test_verify_and_parse_no_signature(webhook_handler):
    """Test webhook parsing without signature verification"""
    payload = b'{"type": "user.login", "user_id": "123"}'

    event = webhook_handler.verify_and_parse(payload)

    assert event["type"] == "user.login"
    assert event["user_id"] == "123"


def test_get_event_type(webhook_handler):
    """Test getting event type from event"""
    event = {"type": "user.login", "user_id": "123"}

    assert webhook_handler.get_event_type(event) == "user.login"


def test_get_user_id(webhook_handler):
    """Test getting user ID from event"""
    event = {"type": "user.login", "user_id": "123"}

    assert webhook_handler.get_user_id(event) == "123"


def test_is_user_event(webhook_handler):
    """Test checking if event is a user event"""
    user_event = {"type": "user.login"}
    other_event = {"type": "app.created"}

    assert webhook_handler.is_user_event(user_event) is True
    assert webhook_handler.is_user_event(other_event) is False
