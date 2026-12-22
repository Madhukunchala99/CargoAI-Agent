"""Explicit isolated browser test harness. Never deploy. Uses temporary SQLite and mocked identity."""
import sys,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"backend"))
from sqlalchemy import create_engine,event,insert
from fastapi import Header,HTTPException
from app.ingest import initialize
from app.db import Repository,users,now
from app.main import create_app
from app.firebase_auth import get_current_user
from app import permissions,enterprise,admin,intelligence
from fake_model import TestModel
from test_requirements import approval_fixture
from app.tools import build_tools
from app import main as main_module
tmp=tempfile.TemporaryDirectory()
db=create_engine("sqlite:///"+str(Path(tmp.name)/"test.sqlite"),connect_args={"check_same_thread":False})
@event.listens_for(db,"connect")
def conn(dbapi,_):
    dbapi.create_collation("utf8mb4_bin",lambda a,b:(a>b)-(a<b))
    dbapi.execute("PRAGMA foreign_keys=ON")
initialize(db)
with db.begin() as c:
    c.execute(insert(users).values(uid="browser-admin",email="planner@example.test",name="Demo Planner",role="admin",created_at=now()))
repo=Repository(db)
for mod in (permissions,enterprise,admin):mod.engine=lambda:db
intelligence.Repository=lambda:repo
def identity(authorization:str|None=Header(default=None)):
    if authorization!="Bearer browser-test-only":raise HTTPException(401,"Test token required")
    return {"uid":"browser-admin","email":"planner@example.test","name":"Demo Planner","email_verified":True}
main_module.build_tools=lambda repo:list(approval_fixture({t.name:t for t in build_tools(repo)}).values())
app=create_app(repo,lambda:TestModel(batches=[[("get_shipment_details",{"shipment_id":"SHP0017"})]]),Path(tmp.name)/"checkpoints.sqlite")
app.dependency_overrides[get_current_user]=identity
