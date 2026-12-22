"""Pure deterministic business calculations; timestamps in UTC, money in INR."""
from datetime import datetime,timezone,timedelta
from math import ceil
def dt(value):
    if not value:return None
    try:
        d=datetime.fromisoformat(str(value).replace("Z","+00:00"))
        return d.astimezone(timezone.utc) if d.tzinfo else None
    except (ValueError,TypeError):return None
def hours(a,b):
    x,y=dt(a),dt(b)
    return round((x-y).total_seconds()/3600,2) if x and y else None
def stock(row,snapshot):
    available=row.get("available_quantity"); daily=row.get("daily_consumption_units"); dated=dt(row.get("inventory_as_of_utc")); snap=dt(snapshot)
    cover=round(available/daily,2) if available is not None and available>=0 and daily is not None and daily>0 else None
    stale=(snap-dated).total_seconds()/86400 if snap and dated else None
    return {"cover_days_at_record":cover,"stockout_projection_utc":(dated+timedelta(days=cover)).isoformat() if dated and cover is not None else None,"age_days":round(stale,2) if stale is not None else None,"stale":stale is None or stale>2 or stale<0,"below_safety_stock":available<row["safety_stock_quantity"] if available is not None and row.get("safety_stock_quantity") is not None else None,"quantity_conflict":available!=row["on_hand_quantity"]-row["reserved_quantity"] if all(row.get(k) is not None for k in ("available_quantity","on_hand_quantity","reserved_quantity")) else None}
def shipment_delay(row,snapshot):
    actual=row.get("actual_arrival_utc")
    planned=row.get("planned_arrival_utc")
    delay=hours(actual,planned)
    overdue=hours(snapshot,planned) if not actual and row.get("current_status")!="Delivered" else None
    return {"actual_delay_hours":delay,"overdue_without_arrival_hours":max(0,overdue) if overdue is not None else None,"current_eta":None,"eta_note":"Source lacks revised ETA; overdue is not a forecast."}
def tracking_analysis(rows,snapshot):
    valid=[r for r in rows if dt(r.get("event_timestamp_utc")) and r.get("source_timezone")=="UTC" and dt(r["event_timestamp_utc"])<=dt(snapshot)]
    groups={}
    for r in valid:
        key=tuple(r.get(k) for k in ("event_timestamp_utc","event_type","location","status"))
        groups.setdefault(key,r)
    unique=sorted(groups.values(),key=lambda r:dt(r["event_timestamp_utc"]))
    slots={}
    for r in unique: slots.setdefault((r["event_timestamp_utc"],r["event_type"]),set()).add((r["location"],r["status"]))
    conflicts=[{"timestamp":k[0],"event":k[1],"observations":sorted(v)} for k,v in slots.items() if len(v)>1]
    dwell=[]; pending={}
    # Pair earliest subsequent departure at same location after an arrival; repeated arrivals flag ambiguity.
    for r in unique:
        k=r["location"]; kind=r["event_type"]
        if kind=="Arrived at Transshipment": pending.setdefault(k,[]).append(r)
        if kind=="Departed Transshipment" and pending.get(k):
            arr=pending.pop(k)
            if len(arr)==1: dwell.append({"location":k,"hours":hours(r["event_timestamp_utc"],arr[0]["event_timestamp_utc"]),"event_ids":[arr[0]["tracking_event_id"],r["tracking_event_id"]]})
    latest=unique[-1] if unique else None
    age=hours(snapshot,latest["event_timestamp_utc"]) if latest else None
    return {"records":len(rows),"usable_observations":len(unique),"duplicate_observations":len(valid)-len(unique),"invalid_or_future":len(rows)-len(valid),"conflicts":conflicts[:10],"conflict_count":len(conflicts),"latest":latest,"latest_age_hours":age,"stale_tracking":age is None or age>48,"unambiguous_transshipment_dwell":dwell[:10],"recent_observations":unique[-6:],"revision_count":None,"note":"No ETA-update field or device telemetry in source; repeated event types alone do not establish ETA revisions."}
def budget(row):
    if row.get("currency")!="INR":return {"remaining_inr":None,"note":"Unsupported currency"}
    vals=[row.get(k) for k in ("allocated_budget_inr","actual_expenditure_inr","committed_costs_inr")]
    if any(v is None for v in vals):return {"remaining_inr":None}
    a,s,c=vals; rem=a-s-c
    return {"remaining_inr":rem,"utilization_pct":round((s+c)/a*100,2) if a>0 else None,"recorded_remaining_conflict":rem!=row.get("available_budget_inr")}
def cost(rate):
    if rate.get("currency")!="INR":return None
    a,b=rate.get("base_rate_inr"),rate.get("expedite_surcharge_inr")
    return round(a+b,2) if a is not None and b is not None else None
def risk(shipment,cover,orders,customs,snapshot):
    d=shipment_delay(shipment,snapshot); handling=(shipment.get("handling_requirement") or "").lower()
    cold=any(x in handling for x in ("temperature","cold","refrigerat"))
    customs_review=any(r.get("document_status") in ("Pending","Under Review") for r in customs)
    unresolved=shipment.get("current_status")!="Delivered"
    score=0; reasons=[]
    if unresolved and (shipment.get("current_status")=="Delayed" or (d["overdue_without_arrival_hours"] or 0)>0):score+=30;reasons.append("Delay/overdue recorded")
    if unresolved and (d["overdue_without_arrival_hours"] or 0)>72:score+=15;reasons.append("Overdue >72 hours")
    low=cover and cover.get("cover_days_at_record") is not None and cover["cover_days_at_record"]<=3
    if unresolved and low:score+=30;reasons.append("Historical stock cover <=3 days; refresh stock")
    if unresolved and any(r["priority"] in ("High","Critical") and r["order_status"]!="Fulfilled" for r in orders):score+=25;reasons.append("Open high/critical customer order")
    if unresolved and customs_review:score+=20;reasons.append("Customs review required")
    if unresolved and cold:reasons.append("Temperature-sensitive cargo: verify quality controls; no release decision")
    score=min(score,100)
    return {"score":score,"level":"Critical" if score>=80 else "High" if score>=55 else "Medium" if score>=30 else "Low" if reasons or not unresolved else "Unknown","reasons":reasons,"quality_review":unresolved and cold,"compliance_review":unresolved and customs_review,"expedite_eligible":unresolved and not cold and not customs_review,"score_note":"Transparent classroom heuristic; not calibrated probability."}
