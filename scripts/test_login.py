
from iam_api.core.database import SessionLocal
from iam_api.modules.authentication.services.login import (
    InactiveAccountError,
    InvalidCredentialsError,
    authenticate_user,
)


def main():
    email="registration_test@example.com"
    password="SecurePassword123!"

    with SessionLocal() as db:
        try:
            token = authenticate_user(db, email, password)

            print("Login successful!")
            print("Access token:")
            print(token)

        except InvalidCredentialsError as exc:
            print("Authentication failed:", exc)

        except InactiveAccountError as exc:
            print("Account unavailable:", exc)


if __name__ == "__main__":
    main()