import argparse

from firebase_admin import auth
from sqlalchemy import select, update

from backend.app.firebase_auth import initialize_firebase
from backend.app.db import engine, users


def main():

    parser = argparse.ArgumentParser(
        description="Manage Cargo AI user roles."
    )

    parser.add_argument("--email", required=True)

    parser.add_argument(
        "--role",
        required=True,
        choices=[
            "admin",
            "manager",
            "analyst",
            "viewer"
        ]
    )

    args = parser.parse_args()

    app = initialize_firebase()

    firebase_user = auth.get_user_by_email(
        args.email,
        app=app
    )

    if firebase_user.disabled:
        raise SystemExit("Firebase account is disabled.")

    if not firebase_user.email_verified:
        raise SystemExit("Verify the account email first.")

    with engine().begin() as conn:

        profile = conn.execute(
            select(users).where(
                users.c.uid == firebase_user.uid
            )
        ).mappings().first()

        if profile is None:
            raise SystemExit(
                "User profile not found. "
                "Sign in to Cargo AI first."
            )

        print("Email:", firebase_user.email)
        print("Current role:", profile["role"])
        print("Requested role:", args.role)

        confirmation = input(
            "Confirm role change (yes/no): "
        )

        if confirmation.strip().lower() != "yes":
            print("Role change cancelled.")
            return

        conn.execute(
            update(users)
            .where(users.c.uid == firebase_user.uid)
            .values(role=args.role)
        )

    print("User role updated successfully.")
    print("Assigned role:", args.role)


if __name__ == "__main__":
    main()