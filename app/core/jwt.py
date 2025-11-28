# app/core/jwt.py
import base64
import hmac
import hashlib
import json
from datetime import datetime, timedelta
from app.core.config import settings

def base64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('utf-8')

def create_access_token(data: dict):
    header = {"alg": settings.JWT_ALGORITHM, "typ": "JWT"}
    payload = data.copy()
    payload["exp"] = int((datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)).timestamp())

    # Encode header and payload
    header_encoded = base64url_encode(json.dumps(header).encode('utf-8'))
    payload_encoded = base64url_encode(json.dumps(payload).encode('utf-8'))

    # Create signature
    message = f"{header_encoded}.{payload_encoded}"
    signature = base64url_encode(
        hmac.new(
            settings.JWT_SECRET_KEY.encode('utf-8'),
            message.encode('utf-8'),
            hashlib.sha256
        ).digest()
    )

    return f"{header_encoded}.{payload_encoded}.{signature}"

def verify_token(token: str):
    try:
        header_encoded, payload_encoded, signature = token.split('.')

        # Verify signature
        message = f"{header_encoded}.{payload_encoded}"
        expected_signature = base64url_encode(
            hmac.new(
                settings.JWT_SECRET_KEY.encode('utf-8'),
                message.encode('utf-8'),
                hashlib.sha256
            ).digest()
        )

        if not hmac.compare_digest(signature, expected_signature):
            return None

        # Decode payload
        payload = json.loads(
            base64.urlsafe_b64decode(payload_encoded + '==='[: (4 - len(payload_encoded) % 4) % 4]).decode('utf-8')
        )

        # Check expiration
        if payload.get('exp', 0) < datetime.utcnow().timestamp():
            return None

        return payload
    except Exception:
        return None
