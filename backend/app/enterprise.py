"""Employee admission and access-session monitoring. No credentials returned."""
from datetime import datetime, timezone, timedelta
from typing import Literal
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select, insert, update
from .db import engine, users, invitations, access_sessions, now
from .permissions import require_admin

router=APIRouter(prefix="/api/admin",tags=["Access management"])

class Invitation(BaseModel):
    email: str=Field(min_length=5,max_length=255,pattern=r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
    role: Literal["analyst","manager","admin"]

@router.post("/invitations")
def invite(req: Invitation, admin=Depends(require_admin)):
    email=req.email.lower().strip()
    with engine().begin() as c:
        if c.execute(select(users.c.uid).where(users.c.email==email,users.c.role.in_(["admin","manager","analyst"]))).first():
            raise HTTPException(409,"Employee is already authorized; use Change Role.")
        row=c.execute(select(invitations).where(invitations.c.email==email).with_for_update()).first()
        values=dict(role=req.role,invited_by=admin["uid"],created_at=now(),accepted_at=None)
        if row: c.execute(update(invitations).where(invitations.c.email==email).values(**values))
        else: c.execute(insert(invitations).values(email=email,**values))
    return {"message":"Access invitation saved. Employee must sign in with a verified matching email. No email was sent."}

@router.get("/invitations")
def list_invitations(admin=Depends(require_admin)):
    with engine().connect() as c:
        return [dict(r) for r in c.execute(select(invitations).order_by(invitations.c.created_at.desc())).mappings()]

@router.delete("/invitations/{email}")
def cancel_invite(email: str,admin=Depends(require_admin)):
    from sqlalchemy import delete
    with engine().begin() as c:
        c.execute(delete(invitations).where(invitations.c.email==email.lower(),invitations.c.accepted_at.is_(None)))
    return {"ok":True}

@router.get("/access-sessions")
def activity(admin=Depends(require_admin)):
    cutoff=(datetime.now(timezone.utc)-timedelta(minutes=5)).isoformat()
    with engine().connect() as c:
        rows=c.execute(select(access_sessions.c.user_uid,users.c.email,users.c.name,
              access_sessions.c.created_at,access_sessions.c.last_seen,access_sessions.c.ended_at,
              access_sessions.c.end_reason).join(users,users.c.uid==access_sessions.c.user_uid)
              .order_by(access_sessions.c.created_at.desc()).limit(300)).mappings()
        return [{**row,"recently_active": not row["ended_at"] and row["last_seen"]>=cutoff} for row in rows]

@router.post("/users/{uid}/revoke-sessions")
def revoke(uid: str,admin=Depends(require_admin)):
    if uid==admin["uid"]: raise HTTPException(403,"Use Sign out for your own session.")
    with engine().begin() as c:
        if not c.execute(select(users.c.uid).where(users.c.uid==uid)).first(): raise HTTPException(404,"Employee not found.")
        result=c.execute(update(access_sessions).where(access_sessions.c.user_uid==uid,access_sessions.c.ended_at.is_(None)).values(ended_at=now(),end_reason="admin revoked"))
    return {"message":f"Ended {result.rowcount} application sessions. Authorized employees can sign in again; block access to prevent that."}
