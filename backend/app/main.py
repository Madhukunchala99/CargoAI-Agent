
"""FastAPI API with Firebase-authenticated user sessions."""

import os
import json
import uuid
import sqlite3
import secrets
import threading
import traceback

from pathlib import Path
from fastapi import FastAPI, Header, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, PlainTextResponse
from pydantic import BaseModel, Field
from sqlalchemy import select, insert, update, func, or_
from datetime import datetime, timezone, timedelta
from .db import access_sessions, invitations
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.types import Command

from .config import ROOT, INDEX, model, SNAPSHOT
from .db import (
    Repository,
    sessions,
    conversations,
    investigations,
    messages,
    approvals,
    audit,
    now,
    dumps
)
from .tools import build_tools, sid
from .graph import build_graph
from .review_packet import build_review_packet, manager_payload
from .firebase_auth import get_current_user
from .admin import router as admin_router
from .enterprise import router as enterprise_router
from .intelligence import router as intelligence_router
from .permissions import (
    get_authenticated_profile,
    require_admin,
    require_manager,
    require_analyst,
    require_viewer
)
from .db import users


def uid():
    return uuid.uuid4().hex


def sse(event, payload):
    return "event: " + event + "\ndata: " + dumps(payload) + "\n\n"


class Chat(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    thread_id: str | None = None


class ThreadEdit(BaseModel):
    title: str | None = Field(default=None,max_length=250)
    pinned: bool | None = None
    archived: bool | None = None

class Review(BaseModel):
    decision: str = Field(pattern="^(approve|reject)$")
    reason: str = Field(default="", max_length=1200)


class Resume(BaseModel):
    investigation_id: str


def create_app(repo=None, llm_factory=model, checkpoint_path=None):

    app = FastAPI(title="Cargo AI", version="2.0.0")


    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            os.getenv(
                "FRONTEND_ORIGIN",
                "http://localhost:5173"
            ),
            "http://127.0.0.1:5173"
        ],
        allow_credentials=False,
        allow_methods=["GET", "POST", "PATCH", "DELETE"],
        allow_headers=[
            "Content-Type",
            "X-Session-ID",
            "Authorization"
        ]
    )

    locks = {}
    lock_guard = threading.Lock()

    def repository():
        return repo or Repository()

    def fetch(q):
        with repository().engine.connect() as c:
            return [
                dict(r)
                for r in c.execute(q).mappings()
            ]

    def write(q):
        with repository().engine.begin() as c:
            return c.execute(q).rowcount

    def session(
        x_session_id: str | None = Header(default=None),
        user: dict = Depends(require_viewer)
    ):

        if not x_session_id:
            raise HTTPException(
                401,
                "Authenticated session required."
            )

        rows = fetch(select(access_sessions).where(
            access_sessions.c.id == x_session_id,
            access_sessions.c.user_uid == user["uid"],
            access_sessions.c.ended_at.is_(None)
        ))
        if not rows:
            raise HTTPException(401, "Invalid or ended access session.")
        row = rows[0]
        cutoff = (datetime.now(timezone.utc) - timedelta(hours=24)).isoformat()
        if row["last_seen"] < cutoff:
            write(update(access_sessions).where(access_sessions.c.id == x_session_id)
                  .values(ended_at=now(), end_reason="expired"))
            raise HTTPException(401, "Session expired. Sign in again.")
        if row["last_seen"] < (datetime.now(timezone.utc)-timedelta(minutes=1)).isoformat():
            write(update(access_sessions).where(access_sessions.c.id == x_session_id,
                  access_sessions.c.ended_at.is_(None)).values(last_seen=now()))
        return row["workspace_id"]

    app.include_router(admin_router, dependencies=[Depends(session)])
    app.include_router(enterprise_router, dependencies=[Depends(session)])
    app.include_router(intelligence_router, dependencies=[Depends(session)])

    def owner(thread, session_id):

        rows = fetch(
            select(conversations).where(
                conversations.c.id == thread,
                conversations.c.session_id == session_id,
                conversations.c.deleted_at.is_(None)
            )
        )

        if not rows:
            raise HTTPException(
                404,
                "Conversation not found."
            )

        return rows[0]

    def acquire(thread):

        with lock_guard:
            lock = locks.setdefault(
                thread,
                threading.Lock()
            )

        if not lock.acquire(blocking=False):
            raise HTTPException(
                409,
                "This conversation is already running."
            )

        return lock

    def open_graph():

        path = Path(
            checkpoint_path
            or os.getenv("CHECKPOINT_PATH")
            or ROOT / "data/processed/checkpoints.sqlite"
        )

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        conn = sqlite3.connect(
            path,
            check_same_thread=False,
            timeout=30
        )

        try:
            return (
                build_graph(
                    llm_factory(),
                    build_tools(repository()),
                    SqliteSaver(conn)
                ),
                conn
            )

        except Exception:
            conn.close()
            raise

    def persist_event(inv, event):

        write(
            insert(audit).values(
                id=uid(),
                investigation_id=inv,
                event=str(event["stage"])[:80],
                detail=dumps(event),
                created_at=now()
            )
        )

    def stream(
        graph,
        conn,
        inp,
        thread,
        inv,
        lock,
        review_id=None,
        review=None,
        reviewer_user=None,
        private_review=False
    ):

        config = {
            "configurable": {
                "thread_id": thread
            },
            "recursion_limit": 100
        }

        last = 0
        state = {}

        try:
            if not private_review:
                yield sse("progress", {"stage":"started","detail":"Request accepted. Preparing investigation context."})

            if inp is None or isinstance(inp, Command):

                last = len(
                    graph.get_state(config)
                    .values.get("events", [])
                )

            for update_chunk in graph.stream(
                inp,
                config,
                stream_mode="updates"
            ):

                for node, result in update_chunk.items():

                    if node == "__interrupt__":
                        continue

                    if isinstance(result, dict):

                        state.update(result)

                        events = result.get("events", [])

                        for event in events[last:]:

                            persist_event(inv, event)

                            if not private_review:
                                yield sse("progress", event)

                        if events:
                            last = len(events)

            snapshot = graph.get_state(config)
            state = snapshot.values

            pending = bool(
                state.get("approval", {}).get("status")
                == "pending"
                and snapshot.next
            )

            report = (
                state.get("response", "")
                or "No response was generated."
            )

            status = (
                "awaiting_confirmation"
                if pending
                else "completed"
            )

            if review_id:

                write(
                    update(approvals)
                    .where(approvals.c.id == review_id)
                    .values(
                        status=(
                            "approved"
                            if review.decision == "approve"
                            else "rejected"
                        ),
                        reviewer=(
                            reviewer_user.get("name")
                            or reviewer_user.get("email")
                            or reviewer_user["uid"]
                        )[:100],
                        reviewer_uid=reviewer_user["uid"],
                        reason=review.reason,
                        decided_at=now()
                    )
                )

            approval_id = None

            if pending:

                existing = fetch(
                    select(approvals).where(
                        approvals.c.investigation_id == inv,
                        approvals.c.status.in_(["draft", "pending"])
                    )
                )

                if existing:

                    approval_id = existing[0]["id"]
                    if existing[0]["status"] == "pending":
                        status = "awaiting_approval"

                else:

                    approval_id = uid()

                    write(
                        insert(approvals).values(
                            id=approval_id,
                            investigation_id=inv,
                            thread_id=thread,
                            status="draft",
                            payload=dumps(build_review_packet(state)),
                            created_at=now()
                        )
                    )

            write(
                update(investigations)
                .where(investigations.c.id == inv)
                .values(
                    status=status,
                    report=report,
                    trace=dumps(state.get("events", []))
                )
            )

            write(
                insert(messages).values(
                    id=uid(),
                    thread_id=thread,
                    role="assistant",
                    content=report,
                    created_at=now()
                )
            )

            write(
                update(conversations)
                .where(conversations.c.id == thread)
                .values(updated_at=now())
            )

            if private_review:
                yield sse(
                    "result",
                    {
                        "text": "Simulated review recorded successfully.",
                        "status": status,
                        "approval_id": review_id
                    }
                )
                return

            yield sse(
                "result",
                {
                    "thread_id": thread,
                    "investigation_id": inv,
                    "text": report,
                    "status": status,
                    "approval_id": approval_id,
                    "route": state.get("route", {}).get("intent")
                }
            )

        except Exception as exc:

            # Detailed diagnostic logging.
            print(
                "\n========== INVESTIGATION ERROR ==========",
                flush=True
            )

            print(
                f"Investigation ID: {inv}",
                flush=True
            )

            print(
                f"Error type: {type(exc).__name__}",
                flush=True
            )

            traceback.print_exc()

            print(
                "=========================================\n",
                flush=True
            )

            reason = type(exc).__name__

            try:

                write(
                    update(investigations)
                    .where(investigations.c.id == inv)
                    .values(
                        status="interrupted",
                        trace=dumps(state.get("events", []))
                    )
                )

            except Exception:

                print(
                    "Failed to persist investigation status.",
                    flush=True
                )

                traceback.print_exc()

            yield sse(
                "error",
                {
                    "message": (
                        "Investigation interrupted ("
                        + reason
                        + "). Check Gemini, MySQL or knowledge "
                        "index configuration; resume from "
                        "Investigations if checkpoint exists."
                    ),
                    "investigation_id": inv
                }
            )

        finally:
            conn.close()
            lock.release()

    @app.get("/api/health")
    def health():

        try:

            with repository().engine.connect() as c:

                c.execute(
                    select(func.count()).select_from(sessions)
                )

            db = True

        except Exception:

            db = False

        return {
            "database": db,
            "gemini_configured": bool(
                os.getenv("GOOGLE_API_KEY")
            ),
            "knowledge_index": (
                INDEX / "manifest.json"
            ).exists(),
            "snapshot": SNAPSHOT,
            "tracing_enabled": os.getenv(
                "LANGSMITH_TRACING",
                "false"
            ).lower() == "true"
        }

    @app.post("/api/session")
    def new_session(
        user: dict = Depends(get_current_user)
    ):

        if not user.get("email_verified") or not user.get("email"):
            raise HTTPException(403, "Verify your email before accessing Cargo AI.")
        email = user["email"].strip().lower()
        bootstrap = os.getenv("BOOTSTRAP_ADMIN_EMAIL", "").strip().lower()
        with repository().engine.begin() as conn:
            existing = conn.execute(select(users).where(users.c.uid == user["uid"]).with_for_update()).mappings().first()
            if existing and existing["role"] in ("admin", "manager", "analyst"):
                role = existing["role"]
            else:
                invite = conn.execute(select(invitations).where(
                    invitations.c.email == email, invitations.c.accepted_at.is_(None)
                ).with_for_update()).mappings().first()
                if invite:
                    role = invite["role"]
                elif bootstrap and email == bootstrap and not conn.execute(
                    select(users.c.uid).where(users.c.role == "admin").limit(1)
                ).first():
                    role = "admin"
                else:
                    raise HTTPException(403, "Access is invitation-only. Contact an administrator.")
                if invite:
                    conn.execute(update(invitations).where(invitations.c.email == email).values(accepted_at=now()))
            profile = dict(email=email, name=user.get("name"), role=role, last_login=now())
            if existing:
                conn.execute(update(users).where(users.c.uid == user["uid"]).values(**profile))
            else:
                conn.execute(insert(users).values(uid=user["uid"], created_at=now(), **profile))
            workspace = conn.execute(select(sessions.c.id).where(sessions.c.user_uid == user["uid"])
                .order_by(sessions.c.created_at, sessions.c.id).limit(1)).scalar_one_or_none()
            if not workspace:
                workspace = secrets.token_hex(32)
                conn.execute(insert(sessions).values(id=workspace,user_uid=user["uid"],created_at=now()))
            access = secrets.token_hex(32)
            conn.execute(insert(access_sessions).values(id=access,workspace_id=workspace,
                user_uid=user["uid"],created_at=now(),last_seen=now()))
        return {"session_id": access}

    @app.post("/api/logout")
    def logout(x_session_id: str = Header(), user: dict = Depends(get_current_user)):
        write(update(access_sessions).where(access_sessions.c.id == x_session_id,
            access_sessions.c.user_uid == user["uid"],access_sessions.c.ended_at.is_(None))
            .values(ended_at=now(),end_reason="logout"))
        return {"ok": True}

    @app.get("/api/me")
    def current_profile(
        s=Depends(session),
        user: dict = Depends(get_authenticated_profile)
    ):
        return {
            "uid": user["uid"],
            "email": user.get("email"),
            "name": user.get("name"),
            "role": user["role"],
            "email_verified": user.get(
                "email_verified", False
            )
        }

    @app.get("/api/conversations")
    def threads(s=Depends(session)):

        return fetch(
            select(conversations)
            .where(conversations.c.session_id == s, conversations.c.deleted_at.is_(None))
            .order_by(conversations.c.pinned.desc(), conversations.c.updated_at.desc())
        )

    @app.patch("/api/conversations/{thread}")
    def edit_thread(thread: str, req: ThreadEdit, s=Depends(session)):
        owner(thread,s)
        lock=acquire(thread)
        try:
            changes=req.model_dump(exclude_none=True)
            if "title" in changes:
                changes["title"]=changes["title"].strip()
                if not changes["title"]: raise HTTPException(422,"Title cannot be blank.")
            if changes:
                write(update(conversations).where(conversations.c.id==thread).values(**changes))
            return owner(thread,s)
        finally: lock.release()

    @app.delete("/api/conversations/{thread}")
    def delete_thread(thread: str, s=Depends(session)):
        owner(thread,s)
        lock=acquire(thread)
        try:
            if fetch(select(investigations.c.id).where(investigations.c.thread_id==thread,
                investigations.c.status.in_(["running","interrupted","awaiting_approval","awaiting_confirmation"]))):
                raise HTTPException(409,"Finish or resolve the investigation before deleting this chat.")
            # Soft delete: approval, report and audit evidence retained.
            write(update(conversations).where(conversations.c.id==thread).values(deleted_at=now()))
            return {"ok":True}
        finally: lock.release()

    @app.get("/api/conversations/{thread}/messages")
    def get_messages(thread: str, s=Depends(session)):

        owner(thread, s)

        return fetch(
            select(messages)
            .where(messages.c.thread_id == thread)
            .order_by(messages.c.created_at)
        )

    @app.post("/api/chat")
    def chat(
        req: Chat,
        s=Depends(session),
        user: dict = Depends(require_analyst)
    ):

        thread = req.thread_id or uid()

        if req.thread_id:
            owner(thread, s)

        lock = acquire(thread)

        try:

            if not req.thread_id:

                write(
                    insert(conversations).values(
                        id=thread,
                        session_id=s,
                        title=req.message[:100],
                        updated_at=now()
                    )
                )

            if fetch(
                select(investigations).where(
                    investigations.c.thread_id == thread,
                    investigations.c.status.in_([
                        "awaiting_approval",
                        "awaiting_confirmation",
                        "interrupted",
                        "running"
                    ])
                )
            ):

                raise HTTPException(
                    409,
                    "An investigation is unfinished. "
                    "Resume or review it, or start a new chat."
                )

            try:

                graph, conn = open_graph()

            except Exception as e:

                traceback.print_exc()

                raise HTTPException(
                    503,
                    "Gemini not configured or agent unavailable. "
                    "Set GOOGLE_API_KEY and verify dependencies."
                ) from e

            hist = fetch(
                select(messages)
                .where(messages.c.thread_id == thread)
                .order_by(messages.c.created_at)
            )

            inv = uid()

            write(
                insert(investigations).values(
                    id=inv,
                    thread_id=thread,
                    objective=req.message,
                    status="running",
                    created_at=now(),
                    report="",
                    trace="[]"
                )
            )

            write(
                insert(messages).values(
                    id=uid(),
                    thread_id=thread,
                    role="user",
                    content=req.message,
                    created_at=now()
                )
            )

            return StreamingResponse(
                stream(
                    graph,
                    conn,
                    {
                        "objective": req.message,
                        "investigation_id": inv,
                        "history": [
                            {
                                "role": m["role"],
                                "content": m["content"]
                            }
                            for m in hist[-12:]
                        ]
                    },
                    thread,
                    inv,
                    lock
                ),
                media_type="text/event-stream",
                headers={
                    "Cache-Control": "no-cache",
                    "X-Accel-Buffering": "no"
                }
            )

        except Exception:

            lock.release()
            raise

    @app.get("/api/dashboard")
    def dashboard(s=Depends(session)):

        ts = {
            t.name: t
            for t in build_tools(repository())
        }

        d = ts["management_overview"].invoke({})

        d["pending_approvals"] = len(
            fetch(
                select(approvals)
                .join(
                    conversations,
                    approvals.c.thread_id == conversations.c.id
                )
                .where(
                    conversations.c.session_id == s,
                    approvals.c.status == "pending"
                )
            )
        )

        return d

    @app.get("/api/shipments")
    def shipments(
        hub: str | None = None,
        status: str | None = None,
        q: str = "",
        s=Depends(session)
    ):

        from collections import defaultdict
        from .analytics import stock, risk

        f = {
            k: v
            for k, v in {
                "destination_hub_id": hub,
                "current_status": status
            }.items()
            if v
        }

        repo_instance = repository()

        rows = repo_instance.rows("shipments", f)

        inv = {
            (r["sku_id"], r["hub_id"]): stock(r, SNAPSHOT)
            for r in repo_instance.rows("inventory")
        }

        om = defaultdict(list)
        cm = defaultdict(list)

        for r in repo_instance.rows("orders"):
            om[r["shipment_id"]].append(r)

        for r in repo_instance.rows("customs"):
            cm[r["shipment_id"]].append(r)

        for r in rows:

            a = risk(
                r,
                inv.get((
                    r["sku_id"],
                    r["destination_hub_id"]
                )),
                om[r["shipment_id"]],
                cm[r["shipment_id"]],
                SNAPSHOT
            )

            r["risk_level"] = a["level"]
            r["risk_score"] = a["score"]

        if q:

            rows = [
                r for r in rows
                if q.lower() in dumps(r).lower()
            ]

        return rows[:500]

    @app.get("/api/investigations")
    def list_investigations(s=Depends(session)):

        return fetch(
            select(investigations)
            .join(
                conversations,
                investigations.c.thread_id == conversations.c.id
            )
            .where(conversations.c.session_id == s)
            .order_by(investigations.c.created_at.desc())
        )

    @app.get("/api/investigations/{inv}/report")
    def report(inv: str, s=Depends(session)):

        rows = fetch(
            select(investigations).where(
                investigations.c.id == inv
            )
        )

        if not rows:
            raise HTTPException(404)

        if not fetch(select(conversations.c.id).where(conversations.c.id==rows[0]["thread_id"],conversations.c.session_id==s)):
            raise HTTPException(404,"Investigation not found.")
        return PlainTextResponse(
            rows[0]["report"] or "Report not available",
            media_type="text/markdown",
            headers={
                "Content-Disposition":
                    f'attachment; filename="cargo-{inv}.md"'
            }
        )

    @app.post("/api/resume")
    def resume(
        req: Resume,
        s=Depends(session),
        user: dict = Depends(require_analyst)
    ):

        rows = fetch(
            select(investigations).where(
                investigations.c.id == req.investigation_id
            )
        )

        if not rows:
            raise HTTPException(404)

        r = rows[0]
        thread = r["thread_id"]

        owner(thread, s)

        if r["status"] not in ("interrupted", "running"):

            raise HTTPException(
                409,
                "Investigation is not resumable."
            )

        lock = acquire(thread)

        try:

            graph, conn = open_graph()

            state = graph.get_state({
                "configurable": {
                    "thread_id": thread
                }
            })

            if (
                not state.next
                or state.values.get("investigation_id")
                != req.investigation_id
            ):

                hist = fetch(
                    select(messages)
                    .where(messages.c.thread_id == thread)
                    .order_by(messages.c.created_at)
                )

                inp = {
                    "objective": r["objective"],
                    "investigation_id": r["id"],
                    "history": [
                        {
                            "role": m["role"],
                            "content": m["content"]
                        }
                        for m in hist[:-1][-12:]
                    ]
                }

            else:

                inp = None

            write(
                update(investigations)
                .where(investigations.c.id == r["id"])
                .values(status="running")
            )

            return StreamingResponse(
                stream(
                    graph,
                    conn,
                    inp,
                    thread,
                    r["id"],
                    lock
                ),
                media_type="text/event-stream"
            )

        except Exception:

            lock.release()
            raise

    @app.get("/api/approvals")
    def list_approvals(
        s=Depends(session),
        user: dict = Depends(get_authenticated_profile)
    ):

        condition = sessions.c.user_uid == user["uid"]

        if user["role"] in ("admin", "manager"):

            condition = or_(
                condition,
                (
                    sessions.c.user_uid.is_not(None)
                    & (sessions.c.user_uid != user["uid"])
                    & (approvals.c.status == "pending")
                )
            )

        rows = fetch(
            select(
                approvals,
                sessions.c.user_uid.label("requester_uid")
            )
            .join(
                conversations,
                approvals.c.thread_id == conversations.c.id
            )
            .join(
                sessions,
                conversations.c.session_id == sessions.c.id
            )
            .where(condition)
            .order_by(approvals.c.created_at.desc())
        )

        result = []

        for row in rows:

            own_request = (
                row.pop("requester_uid") == user["uid"]
            )

            payload = json.loads(row["payload"])

            if not own_request:

                payload = manager_payload(payload)
                row.pop("thread_id", None)
                row.pop("reviewer_uid", None)

            payload["status"] = row["status"]
            result.append({
                **row,
                "payload": payload,
                "own_request": own_request,
                "can_review": (
                    user["role"] in ("admin", "manager")
                    and not own_request
                    and row["status"] == "pending"
                )
            })

        return result

    @app.post("/api/approvals/{approval_id}/submit")
    def submit_approval(
        approval_id: str,
        s=Depends(session),
        user: dict = Depends(require_analyst)
    ):
        # Only the authenticated owner may submit a private proposal.
        rows = fetch(
            select(approvals)
            .join(conversations, approvals.c.thread_id == conversations.c.id)
            .where(approvals.c.id == approval_id,
                   conversations.c.session_id == s,
                   conversations.c.deleted_at.is_(None))
        )
        if not rows:
            raise HTTPException(404, "Draft not found.")
        a = rows[0]
        if a["status"] != "draft":
            raise HTTPException(409, "Only an unsubmitted draft can be confirmed.")
        lock = acquire(a["thread_id"])
        conn = None
        try:
            graph, conn = open_graph()
            state = graph.get_state({"configurable": {"thread_id": a["thread_id"]}})
            if (state.values.get("investigation_id") != a["investigation_id"]
                    or state.values.get("approval", {}).get("status") != "pending"
                    or not state.next):
                raise HTTPException(409, "The draft checkpoint is unavailable. Start a new investigation; no request was sent.")
            # Transition both records atomically. A duplicate submit cannot send twice.
            with repository().engine.begin() as c:
                changed = c.execute(update(approvals).where(
                    approvals.c.id == approval_id, approvals.c.status == "draft"
                ).values(status="pending")).rowcount
                if changed != 1:
                    raise HTTPException(409, "Draft already submitted or unavailable.")
                changed = c.execute(update(investigations).where(
                    investigations.c.id == a["investigation_id"],
                    investigations.c.status == "awaiting_confirmation"
                ).values(status="awaiting_approval")).rowcount
                if changed != 1:
                    raise HTTPException(409, "Investigation is no longer awaiting confirmation.")
            return {"id": approval_id, "status": "pending"}
        finally:
            if conn is not None:
                conn.close()
            lock.release()

    @app.post("/api/approvals/{approval_id}/decision")
    def decide(
        approval_id: str,
        req: Review,
        s=Depends(session),
        user: dict = Depends(require_manager)
    ):

        reviewer_name = (
            user.get("name")
            or user.get("email")
            or user["uid"]
        )[:100]

        if req.decision == "reject" and not req.reason.strip():

            raise HTTPException(
                422,
                "A rejection reason is required."
            )

        rs = fetch(
            select(
                approvals,
                sessions.c.user_uid.label("requester_uid")
            )
            .join(
                conversations,
                approvals.c.thread_id == conversations.c.id
            )
            .join(
                sessions,
                conversations.c.session_id == sessions.c.id
            )
            .where(
                approvals.c.id == approval_id
            )
        )

        if not rs:
            raise HTTPException(404)

        a = rs[0]
        thread = a["thread_id"]

        if not a["requester_uid"]:
            raise HTTPException(
                404,
                "Approval request unavailable."
            )

        if a["requester_uid"] == user["uid"]:
            raise HTTPException(
                403,
                "You cannot review your own approval request."
            )

        if a["status"] == "draft":
            raise HTTPException(404, "Submitted request not found.")

        if a["status"] != "pending":

            raise HTTPException(
                409,
                "Already reviewed."
            )

        lock = acquire(thread)
        conn = None

        try:

            current = fetch(
                select(approvals.c.status).where(
                    approvals.c.id == approval_id
                )
            )

            if not current or current[0]["status"] != "pending":
                raise HTTPException(
                    409,
                    "Approval already reviewed."
                )

            graph, conn = open_graph()

            st = graph.get_state({
                "configurable": {
                    "thread_id": thread
                }
            })

            if (
                st.values.get("investigation_id")
                != a["investigation_id"]
                or st.values.get("approval", {}).get("status")
                != "pending"
                or not st.next
            ):

                raise HTTPException(
                    409,
                    "No matching pending checkpoint."
                )

            return StreamingResponse(
                stream(
                    graph,
                    conn,
                    Command(
                        resume={
                            "decision": req.decision,
                            "reviewer": reviewer_name,
                            "reason": req.reason
                        }
                    ),
                    thread,
                    a["investigation_id"],
                    lock,
                    approval_id,
                    req,
                    user,
                    private_review=True
                ),
                media_type="text/event-stream"
            )

        except Exception:

            if conn is not None:
                conn.close()

            lock.release()
            raise

    return app


app = create_app()
