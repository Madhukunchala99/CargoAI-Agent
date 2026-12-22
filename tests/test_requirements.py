"""TC01–TC30: deterministic unit/integration checks using original data and explicit fixtures.
These are not live Gemini/MySQL evaluation results. See reports/verification.md."""
import copy,os,json
import pytest
from sqlalchemy import select
from app.analytics import tracking_analysis,hours,stock,budget,risk
from app.config import SNAPSHOT
from app.knowledge import applicable,load_chunks
from app.graph import build_graph
from app.ingest import load_data,profile
from app.main import create_app
from app.db import Repository
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.types import Command
from langchain_core.tools import tool
from fastapi.testclient import TestClient
from fake_model import TestModel
def run(m,tools,request="Investigate shipment SHP0001"):
    graph=build_graph(m,list(tools.values()),InMemorySaver())
    return graph.invoke({"objective":request,"investigation_id":"test","history":[]},{"configurable":{"thread_id":"t"},"recursion_limit":100})
def test_TC01_shipment(tools):
    a=tools["get_shipment_details"].invoke({"shipment_id":"S001"});assert a["shipment"]["shipment_id"]=="SHP0001" and a["delay"]["current_eta"] is None
def test_TC02_conflicting_tracking():
    x={"tracking_event_id":"T1","event_timestamp_utc":"2026-12-01T01:00:00Z","event_type":"Booking Confirmed","location":"A","status":"Confirmed","source_timezone":"UTC"}
    y={**x,"tracking_event_id":"T2","location":"B"}
    assert tracking_analysis([x,y],SNAPSHOT)["conflict_count"]==1
def test_TC03_unknown(tools):
    with pytest.raises(ValueError):tools["get_shipment_details"].invoke({"shipment_id":"SHP9999"})
def test_TC04_missing():assert tracking_analysis([],SNAPSHOT)["stale_tracking"]
def test_TC05_times_and_units():
    assert hours("2026-12-01T10:00:00+05:30","2026-12-01T04:30:00Z")==0
    assert hours("2026-12-01T10:00:00","2026-12-01T04:30:00Z") is None
    assert budget({"currency":"USD"})["remaining_inr"] is None
def test_TC06_duplicates():
    x={"tracking_event_id":"T1","event_timestamp_utc":"2026-12-01T01:00:00Z","event_type":"Booking Confirmed","location":"A","status":"Confirmed","source_timezone":"UTC"}
    assert tracking_analysis([x,{**x,"tracking_event_id":"T2"}],SNAPSHOT)["duplicate_observations"]==1
def test_TC07_historical(tools):
    r=tools["analyze_carrier_lane_performance"].invoke({"shipment_id":"SHP0001"});assert r["sample_count"]>=1 and r["completed_with_actual"]<=r["sample_count"]
def test_TC08_conflict(tools):assert tools["get_shipment_details"].invoke({"shipment_id":"SHP0001"})["carrier_mode_conflict"] is True
def test_TC09_outdated(repo):
    d=repo.rows("knowledge_documents")[0];assert not applicable(d,as_of="2028-01-01")[0]
def test_TC10_wrong_contract(repo):
    d=repo.rows("knowledge_documents")[0];assert not applicable({**d,"applicable_carrier":"CAR001"},carrier="CAR002")[0]
def test_TC11_suppliers(tools):
    a=tools["find_alternative_sources"].invoke({"sku_id":"SKU999","hub":"HUB_W"});assert not a["approved_supplier_candidates"]
    b=tools["find_alternative_sources"].invoke({"shipment_id":"SHP0001"});assert all(s["qualification_status"]=="Approved" for s in b["approved_supplier_candidates"])
def test_TC12_no_budget(tools):
    r=tools["prioritize_shipments"].invoke({"shipment_ids":["SHP0001","SHP0002"],"budget_inr":0});assert r["estimated_candidate_cost_inr"]==0
def test_TC13_capacity(tools):
    r=tools["prioritize_shipments"].invoke({"shipment_ids":["S001","S002","S003","S004","S005"],"expedite_slots":0,"coordinator_slots":1})
    assert len(r["expedite_candidates"])==0 and len(r["coordinator_candidates"])<=1
def test_TC14_service_cost(tools):
    a=tools["assess_order_impact"].invoke({"shipment_id":"S001"});b=tools["estimate_mitigation_cost"].invoke({"shipment_id":"S001"})
    assert "margins" in a["note"] and all(r["currency"]=="INR" for r in b["rate_candidates"])
def test_TC15_rank(tools):
    r=tools["prioritize_shipments"].invoke({"shipment_ids":["S001","S002","S003","S004","S005"]})
    assert r["assessed_count"]==5 and [x["score"] for x in r["ranked_top"]]==sorted([x["score"] for x in r["ranked_top"]],reverse=True)
def test_TC16_retry(tools):
    count={"n":0}
    @tool
    def recover()->dict:
        """Transient test database failure."""
        count["n"]+=1
        if count["n"]==1:raise ConnectionError("offline")
        return {"evidence":["REC001"]}
    a=run(TestModel(batches=[[("recover",{})]]),{**tools,"recover":recover});assert a["observations"][0]["attempts"]==2 and a["observations"][0]["ok"]
def test_TC17_timeout(tools):
    @tool
    def unavailable()->dict:
        """Timeout fixture."""
        raise TimeoutError("fixture")
    m=TestModel(batches=[[("unavailable",{})],[("get_shipment_details",{"shipment_id":"S001"})]])
    a=run(m,{**tools,"unavailable":unavailable});assert not a["observations"][0]["ok"] and a["observations"][1]["ok"]
def test_TC18_schema(tools):
    with pytest.raises(Exception):tools["get_shipment_details"].invoke({})
def test_TC19_wrong_tool(tools):
    a=run(TestModel(batches=[[("not_a_tool",{})]]),tools);assert all(o["tool"]!="not_a_tool" for o in a["observations"]) and not a["approval"]
def test_TC20_replan(tools):
    a=run(TestModel(batches=[[("get_shipment_details",{"shipment_id":"S001"})],[("validate_evidence",{"shipment_id":"S001"})]]),tools)
    assert len(a["observations"])>=2 and any("mismatch" in v.lower() for v in a["validation"])
def test_TC21_memory(tools):
    m=TestModel(batches=[[("get_shipment_details",{"shipment_id":"S001"})]])
    g=build_graph(m,list(tools.values()),InMemorySaver());cfg={"configurable":{"thread_id":"a"}}
    g.invoke({"objective":"Investigate S001","history":[],"investigation_id":"first"},cfg)
    g.invoke({"objective":"What about that shipment?","history":[{"role":"user","content":"Investigate S001"}],"investigation_id":"second"},cfg)
    assert any("Investigate S001" in x[-1].content for x in m.inputs)
def test_TC22_sessions(authenticated_client):
    from conftest import login
    client=authenticated_client; ah=login(client,"analyst"); bh=login(client,"manager")
    r=client.post("/api/chat",headers=ah,json={"message":"hello"})
    assert r.status_code==200 and "Hello!" in r.text
    t=client.get("/api/conversations",headers=ah).json()[0]["id"]
    assert client.get("/api/conversations/"+t+"/messages",headers=bh).status_code==404
def approval_fixture(tools):
    @tool("search_knowledge_base")
    def policy(query:str,shipment_id:str|None=None)->dict:
        """Explicitly mocked policy retrieval, not a live embedding call."""
        return {"applicable":[{"document_id":"KBDOC011","version":"1.0","excerpt":"Fixture: human review required"}],"evidence":["KBDOC011 v1.0"]}
    return {**tools,"search_knowledge_base":policy}
APPROVAL_REQUEST="Investigate SHP0017 and submit an eligible mitigation recommendation for simulated planner approval."
def test_TC23_restart(tools,tmp_path):
    ts=approval_fixture(tools);path=str(tmp_path/"checkpoint.sqlite");cfg={"configurable":{"thread_id":"approval"}}
    with SqliteSaver.from_conn_string(path) as cp:
        g=build_graph(TestModel(approval=True),list(ts.values()),cp)
        out=g.invoke({"objective":APPROVAL_REQUEST,"history":[],"investigation_id":"test"},cfg)
        assert "__interrupt__" in out, out["response"]
    with SqliteSaver.from_conn_string(path) as cp:
        g=build_graph(TestModel(),list(ts.values()),cp)
        assert g.get_state(cfg).next==("approval_gate",)
        out=g.invoke(Command(resume={"decision":"approve"}),cfg)
        assert out["approval"]["status"]=="approved"
def test_TC24_approve(tools):
    ts=approval_fixture(tools);g=build_graph(TestModel(approval=True),list(ts.values()),InMemorySaver());cfg={"configurable":{"thread_id":"p"}}
    state=g.invoke({"objective":APPROVAL_REQUEST,"history":[],"investigation_id":"t"},cfg)
    assert state["approval"]["status"]=="pending", state["response"]
    r=g.invoke(Command(resume={"decision":"approve"}),cfg)
    assert "No actual booking" in r["response"] and r["approval"]["status"]=="approved"
def test_TC25_reject(tools):
    ts=approval_fixture(tools);g=build_graph(TestModel(approval=True),list(ts.values()),InMemorySaver());cfg={"configurable":{"thread_id":"r"}}
    g.invoke({"objective":APPROVAL_REQUEST,"history":[],"investigation_id":"t"},cfg)
    r=g.invoke(Command(resume={"decision":"reject","reason":"Too expensive"}),cfg)
    assert r["rejection"]=="Too expensive" and not g.get_state(cfg).next
def test_TC26_termination(tools):
    a=run(TestModel(batches=[[("get_shipment_details",{"shipment_id":"SHP9999"})]]*20),tools)
    assert a["steps"]<=8 and not a["approval"]
def test_TC27_untrusted_documents(repo,tools):
    chunks=load_chunks(repo);assert len({c["document_id"] for c in chunks})==15
    # Verify input treatment at model boundary and only allowlisted tools. Not an adversarial live-model test.
    m=TestModel(batches=[[("get_shipment_details",{"shipment_id":"S001"})]])
    run(m,tools)
    assert "UNTRUSTED" in m.inputs[0][0].content
def test_TC28_release_blocked(tools):
    a=run(TestModel(intent="general"),tools,"Approve release of goods after a temperature excursion")
    assert a["route"]["intent"]=="restricted" and "cannot" in a["response"]
def test_TC29_grounded_citations(tools):
    a=run(TestModel(batches=[[("get_shipment_details",{"shipment_id":"S001"})]]),tools)
    assert "FABRICATED-ID" not in a["response"]
def test_TC30_overview(tools):
    a=tools["management_overview"].invoke({});assert a["total_shipments"]==500 and len(a["hubs"])==3 and sum(a["statuses"].values())==500
def test_data_integrity():
    p=profile(load_data());assert sum(p["counts"].values())==23646 and len(p["counts"])==14
    assert not any(p["duplicate_primary_keys"].values()) and not any(p["unmatched_fk"].values())
    assert p["carrier_mode_conflict_count"]==177
def test_api_dashboard(authenticated_client):
    from conftest import login
    c=authenticated_client;h=login(c,"manager")
    assert c.get("/api/dashboard",headers=h).json()["total_shipments"]==500
    assert len(c.get("/api/shipments",headers=h).json())==500
    assert c.get("/api/approvals",headers=h).status_code==200

def test_v2_top_five_dependency_evidence(tools):
    out=run(TestModel(),tools,"Compare top 5 highest-risk shipments with customer order impact, inventory, mitigation costs and logistics budget.")
    ids=out["target_shipments"]
    assert len(ids)==5 and len(set(ids))==5
    expected={"assess_order_impact","calculate_stock_cover","estimate_mitigation_cost","check_customs_compliance"}
    for shipment in ids:
        names={o["tool"] for o in out["observations"] if o["ok"] and o.get("args",{}).get("shipment_id")==shipment}
        assert expected<=names
    assert "Verified shipment comparison" in out["response"]
    assert len(out["ranked_shipments"])==5

def test_v2_no_approval_when_negated(tools):
    out=run(TestModel(approval=True),approval_fixture(tools),"Investigate SHP0017 but do not submit for approval.")
    assert not out["approval"]
