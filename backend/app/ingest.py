"""Idempotent import. Raw records are never edited; blank values become SQL NULL."""
import csv,json
from pathlib import Path
from sqlalchemy import create_engine,select,delete,func,insert,Integer,Float
from sqlalchemy.schema import CreateTable,CreateIndex
from sqlalchemy.dialects import mysql
from .config import RAW,ROOT,db_url
from .db import metadata,DATASETS,TABLES,PKS,hubs,supplier_skus,sku_compatibility
HUBS={"HUB_W":"Mumbai gateway","HUB_S":"Chennai","HUB_N":"Delhi NCR"}
def load_data():
    data={}
    for name,file in DATASETS.items():
        t=TABLES[name]
        with (RAW/file).open(encoding="utf-8-sig",newline="") as f:
            parsed=[]
            for raw in csv.DictReader(f):
                row={}
                for k,v in raw.items():
                    v=v.strip()
                    row[k]=None if not v else int(v) if isinstance(t.c[k].type,Integer) else float(v) if isinstance(t.c[k].type,Float) else v
                parsed.append(row)
            data[name]=parsed
    return data
def profile(data):
    from collections import Counter
    carrier={r["carrier_id"]:r for r in data["carriers"]}
    shipment={r["shipment_id"]:r for r in data["shipments"]}
    conflicts=[r["shipment_id"] for r in data["shipments"] if r["mode"] not in [x.strip() for x in carrier[r["carrier_id"]]["modes_served"].split(",")]]
    out={"counts":{k:len(v) for k,v in data.items()},"missing":{k:dict(Counter(c for r in v for c,x in r.items() if x is None)) for k,v in data.items()},"duplicate_primary_keys":{k:len(v)-len({r[PKS[k]] for r in v}) for k,v in data.items()},"carrier_mode_conflict_count":len(conflicts),"carrier_mode_conflicts":conflicts,"order_sku_conflicts":[r["order_id"] for r in data["orders"] if r["sku_id"]!=shipment[r["shipment_id"]]["sku_id"]],"tracking_duplicate_observations":len(data["tracking"])-len({(r["shipment_id"],r["event_timestamp_utc"],r["event_type"],r["location"],r["status"]) for r in data["tracking"]})}
    # Check actual relationships before attempting FK-enforced load
    from .db import FK
    ids={k:{r[PKS[k]] for r in v} for k,v in data.items()}; ids["hubs"]=set(HUBS)
    out["unmatched_fk"]={k:[{"id":r[PKS[k]],"column":c,"value":v} for r in rows for c,v in r.items() if c in FK and c!=PKS[k] and v is not None and v not in ids[FK[c].split(".")[0]]] for k,rows in data.items()}
    return out
def initialize(db, data=None, write_report=False):
    data=data or load_data(); report=profile(data)
    if any(report["duplicate_primary_keys"].values()) or any(report["unmatched_fk"].values()): raise ValueError("Source keys require review; import stopped rather than dropping records.")
    metadata.create_all(db)
    with db.begin() as c:
        for table in reversed([hubs]+list(TABLES.values())+[supplier_skus,sku_compatibility]): c.execute(delete(table))
        c.execute(insert(hubs),[{"hub_id":k,"name":v} for k,v in HUBS.items()])
        for k,rows in data.items():
            for start in range(0,len(rows),1000): c.execute(insert(TABLES[k]),rows[start:start+1000])
        for table,rows,col,base,key in [(supplier_skus,data["suppliers"],"supplied_sku_ids","supplier_id","sku_id"),(sku_compatibility,data["skus"],"compatible_sku_ids","sku_id","compatible_sku_id")]:
            pairs=[{base:r[base],key:s.strip()} for r in rows for s in (r[col] or "").split(";") if s.strip()]
            if pairs:
                unique=[dict(p) for p in {tuple(sorted(x.items())) for x in pairs}]
                c.execute(insert(table),unique)
        report["imported_counts"]={k:c.scalar(select(func.count()).select_from(t)) for k,t in TABLES.items()}
    if write_report: (ROOT/"reports/data_import_report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    return report
def export():
    data=load_data(); report=profile(data); (ROOT/"reports/data_profile.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    for name,rows in data.items():
        with (ROOT/"data/processed"/DATASETS[name]).open("w",encoding="utf-8",newline="") as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    # Derived audit view for planner review; original rows stay unchanged.
    import pandas as pd
    shipments=pd.DataFrame(data["shipments"])
    tracking=pd.DataFrame(data["tracking"])
    tracking["parsed_time"]=pd.to_datetime(tracking["event_timestamp_utc"],utc=True,errors="coerce")
    latest=tracking.groupby("shipment_id")["parsed_time"].max()
    quality=shipments[["shipment_id","current_status","actual_arrival_utc"]].copy()
    quality["carrier_mode_conflict"]=quality["shipment_id"].isin(report["carrier_mode_conflicts"])
    quality["missing_actual_arrival"]=quality["actual_arrival_utc"].isna()
    quality["latest_tracking_utc"]=quality["shipment_id"].map(latest)
    quality["tracking_age_hours"]=(pd.Timestamp("2026-12-08T00:00:00Z")-quality["latest_tracking_utc"]).dt.total_seconds()/3600
    quality.to_csv(ROOT/"data/processed/shipment_quality_flags.csv",index=False)
    (ROOT/"database/schema.sql").write_text("-- Run after creating cargo_ai database. Source data is imported with scripts/import_datasets.py.\n"+ "\n\n".join(str(CreateTable(t).compile(dialect=mysql.dialect())).strip()+";" for t in metadata.sorted_tables)+"\n"+"\n".join(str(CreateIndex(i).compile(dialect=mysql.dialect()))+";" for t in metadata.sorted_tables for i in t.indexes),encoding="utf-8")
if __name__=="__main__": export()
