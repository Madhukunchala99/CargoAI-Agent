"""Test auth, tenant isolation, history lifecycle and approval boundary."""
from conftest import login

def test_admission(authenticated_client):
    c=authenticated_client
    assert c.get("/api/dashboard").status_code==401
    for identity in ("blocked","unverified","outsider"):
        assert c.post("/api/session",headers={"Authorization":"Bearer "+identity}).status_code==403
    h=login(c,"analyst")
    assert c.get("/api/admin/users",headers=h).status_code==403
    assert c.get("/api/admin/access-sessions",headers=h).status_code==403

def test_history_and_relogin(authenticated_client):
    c=authenticated_client; a=login(c,"analyst"); b=login(c,"manager")
    assert c.post("/api/chat",headers=a,json={"message":"hello"}).status_code==200
    thread=c.get("/api/conversations",headers=a).json()[0]["id"]
    assert c.patch("/api/conversations/"+thread,headers=b,json={"title":"stolen"}).status_code==404
    assert c.delete("/api/conversations/"+thread,headers=b).status_code==404
    assert c.patch("/api/conversations/"+thread,headers=a,json={"title":"Renamed","pinned":True,"archived":True}).json()["title"]=="Renamed"
    assert c.post("/api/logout",headers=a).status_code==200
    assert c.get("/api/conversations",headers=a).status_code==401
    again=login(c,"analyst")
    assert c.get("/api/conversations/"+thread+"/messages",headers=again).status_code==200
    assert c.delete("/api/conversations/"+thread,headers=again).status_code==200
    assert c.get("/api/conversations/"+thread+"/messages",headers=again).status_code==404

def test_invite_and_revoke(authenticated_client):
    c=authenticated_client; admin=login(c,"admin")
    assert c.post("/api/admin/invitations",headers=admin,json={"email":"outsider@example.test","role":"analyst"}).status_code==200
    outsider=login(c,"outsider")
    assert c.get("/api/me",headers=outsider).json()["role"]=="analyst"
    assert c.post("/api/admin/users/outsider/revoke-sessions",headers=admin).status_code==200
    assert c.get("/api/me",headers=outsider).status_code==401
    assert c.get("/api/admin/access-sessions",headers=admin).status_code==200

def test_scenario_exports(authenticated_client):
    c=authenticated_client; h=login(c,"manager")
    r=c.post("/api/scenario",headers=h,json={"budget_inr":0,"expedite_slots":2,"coordinator_slots":2})
    assert r.status_code==200 and not r.json()["expedite_candidates"]
    assert c.get("/api/exports/shipments.xlsx",headers=h).content.startswith(b"PK")
    assert c.get("/api/intelligence",headers=h).status_code==200

def test_independent_approval(authenticated_client,repo,tools,monkeypatch):
    from app import main
    from test_requirements import approval_fixture,APPROVAL_REQUEST
    from fake_model import TestModel
    from sqlalchemy import select
    from app.db import approvals,investigations
    # The runtime graph and real deterministic shipment tools are used; only policy
    # embeddings and Gemini are mocked. Explicitly targeted test checkpoint.
    monkeypatch.setattr(main,"build_tools",lambda repo:list(approval_fixture(tools).values()))
    actual_build=main.build_graph
    monkeypatch.setattr(main,"build_graph",lambda llm,ts,cp:actual_build(TestModel(approval=True),ts,cp))
    c=authenticated_client; requester=login(c,"manager"); reviewer=login(c,"admin"); analyst=login(c,"analyst")
    r=c.post("/api/chat",headers=requester,json={"message":APPROVAL_REQUEST})
    assert r.status_code==200 and "awaiting_confirmation" in r.text,r.text
    mine=[a for a in c.get("/api/approvals",headers=requester).json() if a["status"]=="draft"]
    aid=mine[0]["id"]
    assert not any(a["id"]==aid for a in c.get("/api/approvals",headers=reviewer).json())
    assert c.post(f"/api/approvals/{aid}/submit",headers=reviewer).status_code==404
    assert c.post(f"/api/approvals/{aid}/submit",headers=analyst).status_code==404
    assert c.post(f"/api/approvals/{aid}/decision",headers=reviewer,json={"decision":"approve"}).status_code==404
    assert c.post(f"/api/approvals/{aid}/submit",headers=requester).json()["status"]=="pending"
    assert c.post(f"/api/approvals/{aid}/submit",headers=requester).status_code==409
    assert c.post(f"/api/approvals/{aid}/decision",headers=requester,json={"decision":"approve"}).status_code==403
    assert c.post(f"/api/approvals/{aid}/decision",headers=analyst,json={"decision":"approve"}).status_code==403
    other=[a for a in c.get("/api/approvals",headers=reviewer).json() if a["id"]==aid][0]
    assert "thread_id" not in other and other["can_review"]
    packet=other["payload"]
    assert packet["review_version"]==1 and packet["total_cost_inr"] is not None
    assert packet["candidates"][0]["policies"] and packet["candidates"][0]["evidence"]
    assert "objective" not in packet and "history" not in packet
    assert c.delete("/api/conversations/"+mine[0]["thread_id"],headers=requester).status_code==409
    review=c.post(f"/api/approvals/{aid}/decision",headers=reviewer,json={"decision":"approve","reason":"Fixture review"})
    assert review.status_code==200 and "Simulated review recorded successfully" in review.text,review.text
    assert c.post(f"/api/approvals/{aid}/decision",headers=reviewer,json={"decision":"approve"}).status_code==409
    with repo.engine.connect() as conn:
        assert conn.execute(select(approvals.c.status).where(approvals.c.id==aid)).scalar()=="approved"
        assert conn.execute(select(investigations.c.status).where(investigations.c.id==mine[0]["investigation_id"])).scalar()=="completed"
