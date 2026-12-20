from uuid import UUID

from iam_api.modules.authentication.services.token import (
    create_access_token,
    decode_access_token,
)

# Generate a valid access token for testing
user_id = UUID("123e4567-e89b-12d3-a456-426614174000")

token = create_access_token(user_id)

# Verify the token
payload = decode_access_token(token)

assert payload["sub"] == str(user_id)
assert payload["type"] == "access"
assert "iat" in payload
assert "exp" in payload
assert "jti" in payload

print("Token verification test passed successfully.")
print("subject:", payload["sub"])
print("Token type:", payload["type"])