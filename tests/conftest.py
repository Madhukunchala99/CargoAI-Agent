import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"backend"))
import pytest
from sqlalchemy import create_engine,event
from sqlalchemy.pool import StaticPool
from app.db import Repository
from app.ingest import initialize
from app.tools import build_tools
@pytest.fixture(scope="session")
def repo(tmp_path_factory):
    # SQLite is strictly an isolated automated-test analogue; runtime is MySQL.
    e=create_engine("sqlite:///"+str(tmp_path_factory.mktemp("db")/"test.sqlite"),connect_args={"check_same_thread":False})
    # StaticPool must be serialized for actual parallel writes; test tool calls are read-only.
    @event.listens_for(e,"connect")
    def fk(dbapi,_):
        dbapi.create_collation("utf8mb4_bin", lambda a,b:(a>b)-(a<b))
        dbapi.execute("PRAGMA foreign_keys=ON")
    initialize(e,write_report=False)
    yield Repository(e)
    e.dispose()
@pytest.fixture
def tools(repo):return {t.name:t for t in build_tools(repo)}

@pytest.fixture
def authenticated_client(repo,tmp_path,monkeypatch):
    from fastapi import Header,HTTPException
    from fastapi.testclient import TestClient
    from sqlalchemy import insert
    from app import permissions,admin,enterprise,intelligence
    from app.db import users,now
    from app.main import create_app
    from app.firebase_auth import get_current_user
    from fake_model import TestModel
    for module in (permissions,admin,enterprise):
        monkeypatch.setattr(module,"engine",lambda:repo.engine)
    monkeypatch.setattr(intelligence,"Repository",lambda:repo)
    # Test tokens are explicit dependency overrides, never production configuration.
    identities={"analyst":("analyst",True),"manager":("manager",True),"admin":("admin",True),"blocked":("viewer",True),"unverified":("analyst",False),"outsider":("none",True)}
    with repo.engine.begin() as c:
        for name,(role, verified) in identities.items():
            if role=="none":continue
            from sqlalchemy import select
            if not c.execute(select(users.c.uid).where(users.c.uid==name)).first():
                c.execute(insert(users).values(uid=name,email=name+"@example.test",name=name,role=role,created_at=now()))
    def fake_identity(authorization:str|None=Header(default=None)):
        key=(authorization or "").removeprefix("Bearer ")
        if key not in identities: raise HTTPException(401,"Test auth required")
        return {"uid":key,"email":key+"@example.test","name":key,"email_verified":identities[key][1]}
    app=create_app(repo,lambda:TestModel(intent="general"),tmp_path/"checkpoint.sqlite")
    app.dependency_overrides[get_current_user]=fake_identity
    return TestClient(app)

def login(client,identity):
    headers={"Authorization":"Bearer "+identity}
    response=client.post("/api/session",headers=headers)
    assert response.status_code==200,response.text
    return {**headers,"X-Session-ID":response.json()["session_id"]}
