"""Read-only snapshot intelligence, constrained scenario and optional public feeds."""
import os, time, urllib.request
from urllib.parse import urlparse
from xml.etree import ElementTree
from datetime import datetime,timezone
from functools import lru_cache
from pydantic import BaseModel,Field
from typing import Literal
from fastapi import APIRouter,Depends,HTTPException
from fastapi.responses import StreamingResponse
from io import BytesIO
from .db import Repository
from .permissions import require_analyst
from .analytics import stock,budget
from .config import SNAPSHOT
from .tools import build_tools
router=APIRouter(prefix="/api",tags=["Intelligence"],dependencies=[Depends(require_analyst)])

@router.get("/intelligence")
def intelligence():
    repo=Repository()
    return {"snapshot":SNAPSHOT,
        "inventory":[{**r,**stock(r,SNAPSHOT)} for r in repo.rows("inventory")],
        "disruptions":repo.rows("disruptions"),"carriers":repo.rows("carriers"),
        "budgets":[{**r,**budget(r)} for r in repo.rows("budgets",{"planning_period":SNAPSHOT[:7]})]}

class Scenario(BaseModel):
    hub:Literal["HUB_W","HUB_N","HUB_S"]|None=None
    budget_inr:float=Field(ge=0,le=1e9)
    expedite_slots:int=Field(ge=0,le=20)
    coordinator_slots:int=Field(ge=0,le=20)

@router.post("/scenario")
def scenario(req:Scenario):
    tool=next(t for t in build_tools(Repository()) if t.name=="prioritize_shipments")
    return tool.invoke(req.model_dump(exclude_none=True))

@router.get("/exports/shipments.xlsx")
def export_shipments():
    from openpyxl import Workbook
    rows=Repository().rows("shipments")
    book=Workbook(); sheet=book.active; sheet.title="Shipments"
    if rows:
        keys=list(rows[0]);sheet.append(keys)
        for row in rows:
            sheet.append([("'"+v if isinstance(v,str) and v.startswith(("=","+","-","@")) else v) for v in (row[k] for k in keys)])
        sheet.freeze_panes="A2";sheet.auto_filter.ref=sheet.dimensions
    notes=book.create_sheet("Read me"); notes.append(["Synthetic snapshot",SNAPSHOT])
    file=BytesIO();book.save(file);file.seek(0)
    return StreamingResponse(file,media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",headers={"Content-Disposition":'attachment; filename="cargo-shipments.xlsx"'})

# Deployment operator controls the sources; never take URLs from chat or browser.
# HTTPS only, no external content is used as agent instructions.
@lru_cache(maxsize=8)
def fetch_market(configured, bucket):
    items=[];errors=[]
    for url in configured.split(",")[:4]:
        url=url.strip()
        if not url: continue
        if urlparse(url).scheme!="https":
            errors.append("Only HTTPS sources are supported.");continue
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"CargoAI/2.0"}),timeout=5) as response:
                raw=response.read(1_000_001)
                if len(raw)>1_000_000: raise ValueError("Feed too large")
            root=ElementTree.fromstring(raw)
            for item in root.findall(".//item")[:15]:
                title=(item.findtext("title") or "").strip()
                link=(item.findtext("link") or "").strip()
                if title and urlparse(link).scheme in ("https","http"):
                    items.append({"title":title[:300],"url":link,"published":item.findtext("pubDate") or "Date not provided","source":urlparse(url).netloc})
        except Exception: errors.append("Unavailable: "+urlparse(url).netloc)
    return {"items":items,"errors":errors,"checked_at":datetime.now(timezone.utc).isoformat(),"configured":bool(configured)}

@router.get("/market")
def market():
    return fetch_market(os.getenv("MARKET_RSS_FEEDS","").strip(),int(time.time()//900))
