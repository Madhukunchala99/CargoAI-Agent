from fastapi import Depends, HTTPException
from sqlalchemy import select

from .firebase_auth import get_current_user
from .db import engine, users


VALID_ROLES = {
    "admin",
    "manager",
    "analyst",
    "viewer"
}


def get_authenticated_profile(
    user: dict = Depends(get_current_user)
):

    with engine().connect() as conn:

        profile = conn.execute(
            select(users).where(
                users.c.uid == user["uid"]
            )
        ).mappings().first()

    if profile is None:
        raise HTTPException(
            status_code=403,
            detail="Initialize your user session first."
        )

    if not user.get("email_verified") or profile["role"] not in {"admin", "manager", "analyst"}:
        raise HTTPException(
            status_code=403,
            detail="Verified, authorized employee access required."
        )

    return {
        **user,
        "role": profile["role"]
    }


def require_roles(*allowed_roles):

    if not allowed_roles or not set(
        allowed_roles
    ).issubset(VALID_ROLES):
        raise ValueError("Invalid role configuration.")

    def check_permission(
        user: dict = Depends(get_authenticated_profile)
    ):

        if user["role"] not in allowed_roles:

            raise HTTPException(
                status_code=403,
                detail="You do not have permission to perform this action."
            )

        return user

    return check_permission


require_admin = require_roles("admin")

require_manager = require_roles(
    "admin",
    "manager"
)

require_analyst = require_roles(
    "admin",
    "manager",
    "analyst"
)

require_viewer = require_roles(
    "admin",
    "manager",
    "analyst",
    "viewer"
)