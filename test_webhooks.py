import hmac
import hashlib
import json

def test_signature_verification():
    secret = "test_secret"
    payload = json.dumps({"test": "data"}).encode()
    
    # Calculate expected signature
    mac = hmac.new(secret.encode(), msg=payload, digestmod=hashlib.sha256)
    expected_signature = f"sha256={mac.hexdigest()}"
    
    # Simulate our app's verification logic
    from app.api.webhooks import verify_signature
    from app.core.config import get_settings
    
    # Mock settings secret
    import app.api.webhooks
    app.api.webhooks.settings.GITHUB_WEBHOOK_SECRET = secret
    
    assert verify_signature(payload, expected_signature) is True
    assert verify_signature(payload, "sha256=wrong") is False
    print("Signature verification test passed!")

if __name__ == "__main__":
    test_signature_verification()
