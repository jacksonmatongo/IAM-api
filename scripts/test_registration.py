from iam_api.core.database import SessionLocal
from iam_api.modules.authentication.schemas.register import RegisterRequest
from iam_api.modules.authentication.services.registration import register_user


def main():
    data = RegisterRequest(
        email="registration_test@example.com",
        password="SecurePassword123!",
        full_name="Registration Test",
        phone=None,
    )

    with SessionLocal() as db:
        user = register_user(db, data)

        print("Registration successful!")
        print("User ID:", user.id)
        print("Email:", user.email)
        print("Status:", user.status)


if __name__ == "__main__":
    main()