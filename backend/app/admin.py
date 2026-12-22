
from typing import Literal
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select, update, insert
from firebase_admin import auth

from .db import engine, users, user_role_audit, now, access_sessions, invitations
from .permissions import require_admin
from .firebase_auth import initialize_firebase


router = APIRouter(
    prefix="/api/admin",
    tags=["User Management"]
)


class RoleUpdate(BaseModel):

    role: Literal[
        "admin",
        "manager",
        "analyst",
        "viewer"
    ]

    reason: str = Field(
        min_length=3,
        max_length=1000
    )


# ==========================================================
# LIST REGISTERED USERS
# ==========================================================

@router.get("/users")
def list_users(
    admin: dict = Depends(require_admin)
):

    with engine().connect() as conn:

        records = conn.execute(
            select(users).order_by(users.c.email)
        ).mappings().all()

    return [dict(record) for record in records]


# ==========================================================
# UPDATE USER ROLE
# ==========================================================

@router.patch("/users/{uid}/role")
def change_user_role(
    uid: str,
    payload: RoleUpdate,
    admin: dict = Depends(require_admin)
):

    reason = payload.reason.strip()

    if len(reason) < 3:
        raise HTTPException(
            status_code=400,
            detail="A valid reason is required."
        )

    if uid == admin["uid"]:
        raise HTTPException(
            status_code=403,
            detail="You cannot change your own role."
        )

    with engine().begin() as conn:

        # Lock user records during permission changes.
        records = conn.execute(
            select(users)
            .order_by(users.c.uid)
            .with_for_update()
        ).mappings().all()

        profiles = {
            record["uid"]: record
            for record in records
        }

        actor = profiles.get(admin["uid"])

        if not actor or actor["role"] != "admin":
            raise HTTPException(
                status_code=403,
                detail="Administrator access required."
            )

        target = profiles.get(uid)

        if target is None:
            raise HTTPException(
                status_code=404,
                detail="User not found."
            )

        old_role = target["role"]
        new_role = payload.role

        if old_role == new_role:
            return {
                "message": "User already has this role.",
                "role": new_role
            }

        # Protect the last administrator.
        admin_count = sum(
            record["role"] == "admin"
            for record in records
        )

        if (
            old_role == "admin"
            and new_role != "admin"
            and admin_count <= 1
        ):
            raise HTTPException(
                status_code=409,
                detail="Cannot remove the last administrator."
            )

        # Verify Firebase account before granting privileges.
        if new_role != "viewer":

            try:
                firebase_user = auth.get_user(
                    uid,
                    app=initialize_firebase()
                )

            except auth.UserNotFoundError:
                raise HTTPException(
                    status_code=404,
                    detail="Firebase account not found."
                )

            except Exception:
                raise HTTPException(
                    status_code=503,
                    detail="Unable to verify Firebase account."
                )

            if firebase_user.disabled:
                raise HTTPException(
                    status_code=403,
                    detail="Firebase account is disabled."
                )

            if not firebase_user.email_verified:
                raise HTTPException(
                    status_code=403,
                    detail="User must verify their email first."
                )

        # Update role.
        conn.execute(
            update(users)
            .where(users.c.uid == uid)
            .values(role=new_role)
        )

        if new_role == "viewer":
            conn.execute(update(access_sessions).where(
                access_sessions.c.user_uid==uid,access_sessions.c.ended_at.is_(None)
            ).values(ended_at=now(),end_reason="access blocked"))
            from sqlalchemy import delete
            conn.execute(delete(invitations).where(invitations.c.email==(target["email"] or "").lower(),
                invitations.c.accepted_at.is_(None)))
        # Record the change in the same transaction.
        conn.execute(
            insert(user_role_audit).values(
                id=uuid4().hex,
                actor_uid=admin["uid"],
                target_uid=uid,
                old_role=old_role,
                new_role=new_role,
                reason=reason,
                created_at=now()
            )
        )

    return {
        "message": "User role updated successfully.",
        "uid": uid,
        "old_role": old_role,
        "new_role": new_role
    }


# ==========================================================
# ROLE CHANGE AUDIT HISTORY
# ==========================================================

@router.get("/audit")
def role_audit_history(
    admin: dict = Depends(require_admin)
):

    actor = users.alias("actor")
    target = users.alias("target")

    query = (
        select(
            user_role_audit,
            actor.c.email.label("actor_email"),
            target.c.email.label("target_email")
        )
        .select_from(
            user_role_audit
            .join(
                actor,
                user_role_audit.c.actor_uid == actor.c.uid
            )
            .join(
                target,
                user_role_audit.c.target_uid == target.c.uid
            )
        )
        .order_by(user_role_audit.c.created_at.desc())
        .limit(200)
    )

    with engine().connect() as conn:

        records = conn.execute(
            query
        ).mappings().all()

    return [dict(record) for record in records]
