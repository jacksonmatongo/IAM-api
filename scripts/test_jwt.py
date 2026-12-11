import jwt

from iam_api.core.config import get_settings
from iam_api.modules.authentication.services.token import (
    create_access_token,
)


def main():
    test_user_id = '01a25a36-d803-7783-86ff-503c9d6949c4'

    token = create_access_token(test_user_id) # type: ignore

    print("Generated access token:")
    print(token)

    decoded_payload = jwt.decode(
        token,
        get_settings().jwt_secret_key,
        algorithms=[get_settings().jwt_algorithm],
    )

    print("\nDecoded JWT payload:")
    print(decoded_payload)

    assert decoded_payload["sub"] == test_user_id
    assert decoded_payload["type"] == "access"
    assert "iat" in decoded_payload
    assert "exp" in decoded_payload
    assert "jti" in decoded_payload

    print("\nJWT verification successful!")


if __name__ == "__main__":
    main()