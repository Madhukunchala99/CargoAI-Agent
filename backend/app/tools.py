"""Typed LangChain tools with read-only repositories and bounded results."""
from collections import Counter,defaultdict
from statistics import mean,pstdev
from typing import Literal
from pydantic import Field
from langchain_core.tools import tool
from .db import Repository
from .config import SNAPSHOT
from .analytics import dt,hours,shipment_delay,tracking_analysis,stock,budget,cost,risk
from .knowledge import retrieve,applicable
HUB = Literal["HUB_W","HUB_S","HUB_N"]
def sid(value):
    # Assignment scenarios refer to S001, but the actual dataset uses SHP0001.
    import re
    value=value.strip().upper()
    if re.fullmatch(r"S\d{1,4}",value):return "SHP"+value[1:].zfill(4)
    if not re.fullmatch(r"SHP\d{4}",value):raise ValueError("Use shipment ID SHP0001 (or scenario alias S001).")
    return value
def build_tools(repo:Repository):
    def shipment(s):
        rows=repo.rows("shipments",{"shipment_id":sid(s)})
        if not rows:raise ValueError("Unknown shipment identifier: "+s)
        return rows[0]
    def refs(rows,key):return [r[key] for r in rows]
    def get_inv(s):
        rows=repo.rows("inventory",{"sku_id":s["sku_id"],"hub_id":s["destination_hub_id"]})
        return {**rows[0],**stock(rows[0],SNAPSHOT)} if rows else None
    def get_risk(s):
        i=get_inv(s); o=repo.rows("orders",{"shipment_id":s["shipment_id"]});c=repo.rows("customs",{"shipment_id":s["shipment_id"]})
        return {**risk(s,i,o,c,SNAPSHOT),"shipment_id":s["shipment_id"],"hub":s["destination_hub_id"],"sku_id":s["sku_id"],"stock_cover_days":i["cover_days_at_record"] if i else None,"stock_stale":i["stale"] if i else None,"order_ids":refs(o,"order_id"),"customs_record_ids":refs(c,"customs_record_id")}
    @tool
    def get_shipment_details(shipment_id:str)->dict:
        """Get one shipment master, carrier, lane, SKU and planned/actual delay facts. Accepts SHP0001 or scenario alias S001."""
        s=shipment(shipment_id); carrier=repo.rows("carriers",{"carrier_id":s["carrier_id"]});lane=repo.rows("lanes",{"lane_id":s["lane_id"]});sku=repo.rows("skus",{"sku_id":s["sku_id"]})
        conflict=bool(carrier and s["mode"] not in [x.strip() for x in carrier[0]["modes_served"].split(",")])
        return {"shipment":s,"carrier":carrier,"lane":lane,"sku":sku,"delay":shipment_delay(s,SNAPSHOT),"carrier_mode_conflict":conflict,"evidence":[s["shipment_id"],s["carrier_id"],s["lane_id"],s["sku_id"]],"snapshot":SNAPSHOT}
    @tool
    def search_shipments(hub:HUB|None=None,status:str|None=None,carrier_id:str|None=None,lane_id:str|None=None,limit:int=20)->dict:
        """Find shipments by destination hub, exact status, carrier or lane. Returns counts and up to 50 examples; use prioritization for full fleet."""
        if not 1<=limit<=50:raise ValueError("limit must be 1..50")
        f={k:v for k,v in {"destination_hub_id":hub,"current_status":status,"carrier_id":carrier_id,"lane_id":lane_id}.items() if v}
        rows=repo.rows("shipments",f)
        return {"total":len(rows),"rows":[{**r,**shipment_delay(r,SNAPSHOT)} for r in rows[:limit]],"evidence":refs(rows[:limit],"shipment_id"),"truncated":len(rows)>limit}
    @tool
    def analyze_tracking_events(shipment_id:str)->dict:
        """Analyse genuine tracking observations, duplicates, contradictions, staleness and unambiguous dwell. Does not invent revised ETA."""
        s=shipment(shipment_id);rows=repo.rows("tracking",{"shipment_id":s["shipment_id"]});a=tracking_analysis(rows,SNAPSHOT)
        return {**a,"shipment_id":s["shipment_id"],"lane_average_dwell_hours":repo.rows("lanes",{"lane_id":s["lane_id"]})[0]["average_port_dwell_hours"],"evidence":[s["shipment_id"]]+refs(a["recent_observations"],"tracking_event_id")}
    @tool
    def analyze_carrier_lane_performance(shipment_id:str|None=None,carrier_id:str|None=None,lane_id:str|None=None)->dict:
        """Compute historical delivered on-time rate, transit mean/variability, delay patterns and recorded alternative carrier performance."""
        if shipment_id:
            s=shipment(shipment_id);carrier_id=s["carrier_id"];lane_id=s["lane_id"]
        if not (carrier_id or lane_id):raise ValueError("Supply shipment, carrier or lane.")
        rows=repo.rows("shipments",{k:v for k,v in {"carrier_id":carrier_id,"lane_id":lane_id}.items() if v})
        done=[r for r in rows if dt(r["actual_arrival_utc"]) and dt(r["planned_arrival_utc"])]
        delays=[hours(r["actual_arrival_utc"],r["planned_arrival_utc"]) for r in done]
        transit=[hours(r["actual_arrival_utc"],r["planned_departure_utc"]) for r in done if dt(r["planned_departure_utc"])]
        all_lane=repo.rows("shipments",{"lane_id":lane_id}) if lane_id else rows
        alt=Counter(r["carrier_id"] for r in all_lane);hist=Counter(r["planned_arrival_utc"][:7] for r in done if hours(r["actual_arrival_utc"],r["planned_arrival_utc"])>0)
        return {"sample_count":len(rows),"completed_with_actual":len(done),"on_time_pct":round(sum(x<=0 for x in delays)/len(delays)*100,2) if delays else None,"late_completed":sum(x>0 for x in delays),"actual_transit_mean_hours":round(mean(transit),2) if transit else None,"transit_std_hours":round(pstdev(transit),2) if transit else None,"late_by_month":dict(hist),"lane_carrier_counts":dict(alt),"reported_carrier_records":repo.rows("carriers",{"carrier_id":list(alt)}) if alt else [],"evidence":refs(done[:30],"shipment_id"),"note":"Historical association not confirmed root cause; source lacks corrective-action history."}
    @tool
    def get_disruption_events(shipment_id:str|None=None,lane_id:str|None=None)->dict:
        """Retrieve disruption events; check whether dates overlap shipment planned transit. Overlap is correlation only."""
        s=shipment(shipment_id) if shipment_id else None
        if s:lane_id=s["lane_id"]
        if not lane_id:raise ValueError("Supply shipment or lane")
        rows=repo.rows("disruptions",{"affected_lane_id":lane_id})
        for r in rows:
            r["overlaps_planned_transit"]=bool(dt(r["start_time_utc"]) and dt(r["end_time_utc"]) and dt(r["start_time_utc"])<=dt(s["planned_arrival_utc"]) and dt(r["end_time_utc"])>=dt(s["planned_departure_utc"])) if s else None
        return {"events":rows,"evidence":refs(rows,"event_id"),"note":"Historical synthetic advisory, not live monitoring."}
    @tool
    def assess_order_impact(shipment_id:str)->dict:
        """Find linked customer orders and actual or lower-bound late penalty exposure; no guarantee or margin inference."""
        s=shipment(shipment_id); rows=repo.rows("orders",{"shipment_id":s["shipment_id"]})
        for r in rows:
            actual=s["actual_arrival_utc"]; overdue=hours(actual or SNAPSHOT,r["committed_delivery_utc"])
            r["estimated_penalty_exposure_inr"]=round(max(0,overdue/24)*r["penalty_clause_inr_per_day"],2) if overdue is not None and r["penalty_clause_inr_per_day"] is not None and r["order_status"]!="Fulfilled" else None
            r["sku_conflict"]=r["sku_id"]!=s["sku_id"]
        return {"orders":rows,"evidence":refs(rows,"order_id"),"note":"Illustrative prorated exposure, not contractual invoice; shipment arrival is not necessarily delivery. Production orders, margins and revised ETA unavailable."}
    @tool
    def calculate_stock_cover(shipment_id:str|None=None,sku_id:str|None=None,hub:HUB|None=None)->dict:
        """Compute stock cover and projected stockout from the dated inventory record; flag stale inventory."""
        if shipment_id:
            s=shipment(shipment_id);sku_id=s["sku_id"];hub=s["destination_hub_id"]
        if not sku_id:raise ValueError("Supply SKU or shipment")
        rows=repo.rows("inventory",{k:v for k,v in {"sku_id":sku_id,"hub_id":hub}.items() if v})
        return {"inventory":[{**r,**stock(r,SNAPSHOT)} for r in rows],"evidence":refs(rows,"inventory_record_id"),"note":"No current stock confirmation. No extrapolation treated as live stock."}
    @tool
    def find_alternative_sources(shipment_id:str|None=None,sku_id:str|None=None,hub:HUB|None=None)->dict:
        """Check same-SKU transfer surplus, approved suppliers, nominal capacity, open POs and compatibility references. Never authorize substitutions."""
        if shipment_id:
            s=shipment(shipment_id);sku_id=s["sku_id"];hub=s["destination_hub_id"]
        if not sku_id:raise ValueError("Supply SKU or shipment")
        inv=repo.rows("inventory",{"sku_id":sku_id});transfer=[]
        for r in inv:
            if r["hub_id"]!=hub:
                a=stock(r,SNAPSHOT);surplus=max(0,r["available_quantity"]-r["safety_stock_quantity"]) if r["available_quantity"] is not None and r["safety_stock_quantity"] is not None else None
                transfer.append({**r,**a,"historical_surplus_units":surplus,"feasibility":"Unverified pending stock and transport confirmation"})
        ids=repo.supplier_ids(sku_id);sup=repo.rows("suppliers",{"supplier_id":ids}) if ids else []
        approved=[r for r in sup if r["qualification_status"]=="Approved" and r["average_lead_time_days"] is not None]
        pos=[r for r in repo.rows("purchase_orders",{"sku_id":sku_id}) if r["order_status"]!="Received"]
        return {"transfer_candidates":transfer,"approved_supplier_candidates":approved,"excluded_suppliers":[r["supplier_id"] for r in sup if r not in approved],"open_purchase_orders":pos[:20],"compatible_sku_references_unverified":repo.compatible_ids(sku_id),"evidence":refs(inv,"inventory_record_id")+refs(approved,"supplier_id")+refs(pos[:20],"po_id"),"note":"Capacity is nominal monthly, not free capacity; MOQ, current quotes and transfer transit are unprovided. Planner verification required."}
    @tool
    def check_customs_compliance(shipment_id:str)->dict:
        """Get customs status and handling requirements; escalate unresolved customs/cold chain to authorized staff."""
        s=shipment(shipment_id);rows=repo.rows("customs",{"shipment_id":s["shipment_id"]});i=get_risk(s)
        return {"customs":rows,"handling_requirement":s["handling_requirement"],"quality_review":i["quality_review"],"compliance_review":i["compliance_review"],"evidence":[s["shipment_id"]]+refs(rows,"customs_record_id"),"note":"No product temperature readings; never assert fit for sale or release."}
    @tool
    def estimate_mitigation_cost(shipment_id:str,demurrage_days:float=0,detention_days:float=0)->dict:
        """Compare effective INR freight and expedite rates along equivalent O/D lanes. Demurrage and detention days are hypothetical user assumptions."""
        if not 0<=demurrage_days<=90 or not 0<=detention_days<=90:raise ValueError("Charge days must be 0..90")
        s=shipment(shipment_id);base=repo.rows("lanes",{"lane_id":s["lane_id"]})[0]
        lanes=[r for r in repo.rows("lanes") if r["origin_location"]==base["origin_location"] and r["destination_location"]==base["destination_location"]]
        lmap={r["lane_id"]:r for r in lanes};cs={r["carrier_id"]:r for r in repo.rows("carriers")}
        rows=[];excluded=[]
        for r in repo.rows("freight_rates",{"lane_id":list(lmap)}):
            if not r["effective_from"]<=SNAPSHOT[:10]<=r["effective_to"] or r["currency"]!="INR" or r["mode"]!=lmap[r["lane_id"]]["mode"] or r["mode"] not in cs[r["carrier_id"]]["modes_served"].split(", ") or cs[r["carrier_id"]]["active_status"]!="Active":
                excluded.append(r["freight_rate_id"]);continue
            total=cost(r)
            if total is None:continue
            if (demurrage_days and r["demurrage_per_day_inr"] is None) or (detention_days and r["detention_per_day_inr"] is None):
                excluded.append(r["freight_rate_id"]);continue
            extra=(r["demurrage_per_day_inr"]*demurrage_days if demurrage_days else 0)+(r["detention_per_day_inr"]*detention_days if detention_days else 0)
            rows.append({**r,"total_estimate_inr":round(total+extra,2),"historical_transit_days":lmap[r["lane_id"]]["average_transit_days"],"feasibility":"Unconfirmed availability, handling, and actual time benefit"})
        rows.sort(key=lambda r:r["total_estimate_inr"])
        return {"rate_candidates":rows[:12],"excluded_rate_ids":excluded,"assumed_charge_days":{"demurrage":demurrage_days,"detention":detention_days},"evidence":refs(rows[:12],"freight_rate_id"),"note":"Rate estimate per source record; basis, booking capacity and real quote unverified."}
    @tool
    def check_logistics_budget(hub:HUB|None=None,period:str|None=None)->dict:
        """Compute allocated minus actual and committed expenditure, defaulting to dataset snapshot month. INR only."""
        period=period or SNAPSHOT[:7];rows=repo.rows("budgets",{"planning_period":period,**({"hub_id":hub} if hub else {})})
        return {"period":period,"budgets":[{**r,**budget(r)} for r in rows],"evidence":refs(rows,"budget_id")}
    @tool
    def search_knowledge_base(query:str,shipment_id:str|None=None,carrier_id:str|None=None,lane_id:str|None=None,category:str|None=None,mode:str|None=None)->dict:
        """Retrieve Gemini-embedded policies and exclude non-applicable versions; use shipment to establish exact context."""
        if shipment_id:
            s=shipment(shipment_id);carrier_id=s["carrier_id"];lane_id=s["lane_id"];category=s["product_category"];mode=s["mode"]
        r=retrieve(repo,query,carrier_id,lane_id,category,mode)
        return {**r,"evidence":[f'{x["document_id"]} v{x["version"]}' for x in r["applicable"]]}
    @tool
    def prioritize_shipments(shipment_ids:list[str]|None=None,hub:HUB|None=None,expedite_slots:int=2,coordinator_slots:int=2,budget_inr:float|None=None)->dict:
        """Rank shipment exposure with deterministic rules and resource limits. Escalate quality/compliance independently; capacity allocation is provisional."""
        if not 0<=expedite_slots<=20 or not 0<=coordinator_slots<=20 or (budget_inr is not None and budget_inr<0):raise ValueError("Invalid capacity or budget")
        ss=[shipment(x) for x in shipment_ids] if shipment_ids else repo.rows("shipments",{"destination_hub_id":hub} if hub else None)
        ss=list({s["shipment_id"]:s for s in ss}.values())
        # Batch read fleet evidence rather than issuing 3 SQL queries per shipment.
        ids=[s["shipment_id"] for s in ss]
        im={(r["sku_id"],r["hub_id"]):stock(r,SNAPSHOT) for r in repo.rows("inventory")}
        om=defaultdict(list);cm=defaultdict(list)
        for r in repo.rows("orders",{"shipment_id":ids}):om[r["shipment_id"]].append(r)
        for r in repo.rows("customs",{"shipment_id":ids}):cm[r["shipment_id"]].append(r)
        ranked=[]
        for s in ss:
            i=im.get((s["sku_id"],s["destination_hub_id"]))
            o=om[s["shipment_id"]];c=cm[s["shipment_id"]]
            ranked.append({**risk(s,i,o,c,SNAPSHOT),"shipment_id":s["shipment_id"],"hub":s["destination_hub_id"],"sku_id":s["sku_id"],"stock_cover_days":i["cover_days_at_record"] if i else None,"stock_stale":i["stale"] if i else None,"order_ids":refs(o,"order_id"),"customs_record_ids":refs(c,"customs_record_id")})
        ranked.sort(key=lambda r:(-r["score"],r["shipment_id"]))
        escalations=[r for r in ranked if r["quality_review"] or r["compliance_review"]]
        chosen=[];spent=0;hub_spent=defaultdict(float)
        budget_rows=repo.rows("budgets",{"planning_period":SNAPSHOT[:7]})
        hub_limits={r["hub_id"]:budget(r)["remaining_inr"] for r in budget_rows}
        for r in ranked:
            if len(chosen)>=expedite_slots:break
            if not r["expedite_eligible"] or r["score"]<30:continue
            options=estimate_mitigation_cost.func(r["shipment_id"])["rate_candidates"]
            if not options:continue
            option=options[0]; amount=option["total_estimate_inr"]
            if budget_inr is not None and spent+amount>budget_inr:continue
            available=hub_limits.get(r["hub"])
            if available is None or hub_spent[r["hub"]]+amount>available:continue
            hub_spent[r["hub"]]+=amount
            chosen.append({"shipment_id":r["shipment_id"],"cost_inr":amount,"rate_id":option["freight_rate_id"],"status":"Candidate only; confirm feasibility and budget"});spent+=amount
        return {"assessed_count":len(ranked),"risk_distribution":dict(Counter(x["level"] for x in ranked)),"ranked_top":ranked[:15],"escalation_count":len(escalations),"escalations":escalations[:15],"expedite_candidates":chosen,"coordinator_candidates":[x["shipment_id"] for x in ranked if x["score"]>=30][:coordinator_slots],"estimated_candidate_cost_inr":round(spent,2),"hypothetical_budget_inr":budget_inr,"hub_budget_limits_inr":hub_limits,"hub_candidate_costs_inr":dict(hub_spent),"evidence":refs(ranked[:15],"shipment_id")+refs(budget_rows,"budget_id"),"note":"Greedy rule-based provisional shortlist, not optimal or approved plan. All urgent hazards require escalation even when resource limits bind."}
    @tool
    def validate_evidence(shipment_id:str)->dict:
        """Cross-check shipment, tracking, stock, linked orders and carrier compatibility; report contradicting or unavailable evidence."""
        a=get_shipment_details.func(shipment_id);b=analyze_tracking_events.func(shipment_id);c=assess_order_impact.func(shipment_id);i=calculate_stock_cover.func(shipment_id)
        flags=[]
        if a["carrier_mode_conflict"]:flags.append("Carrier does not advertise shipment mode.")
        if b["stale_tracking"]:flags.append("Tracking stale or missing.")
        if b["conflict_count"]:flags.append("Tracking contradictions found.")
        if any(r["sku_conflict"] for r in c["orders"]):flags.append("Order SKU differs from shipment SKU.")
        if not i["inventory"] or any(r["stale"] for r in i["inventory"]):flags.append("Inventory missing/stale.")
        flags.append("No revised ETA or confirmed root cause field.")
        return {"flags":flags,"shipment":a["shipment"]["shipment_id"],"evidence":a["evidence"]+b["evidence"]+c["evidence"]+i["evidence"],"requires_review":True}
    @tool
    def management_overview(hub:HUB|None=None)->dict:
        """Aggregate shipment statuses, historical delays, high-risk counts, stockout exposure, carrier and hub statistics, and period budgets."""
        ss=repo.rows("shipments",{"destination_hub_id":hub} if hub else None)
        inv=repo.rows("inventory",{"hub_id":hub} if hub else None); orders=repo.rows("orders");customs=repo.rows("customs")
        im={(x["sku_id"],x["hub_id"]):stock(x,SNAPSHOT) for x in inv};om=defaultdict(list);cm=defaultdict(list)
        for r in orders:om[r["shipment_id"]].append(r)
        for r in customs:cm[r["shipment_id"]].append(r)
        risks=[];hubs=defaultdict(Counter);carriers=defaultdict(Counter);months=defaultdict(Counter)
        for s in ss:
            r=risk(s,im.get((s["sku_id"],s["destination_hub_id"])),om[s["shipment_id"]],cm[s["shipment_id"]],SNAPSHOT)
            risks.append(r);hubs[s["destination_hub_id"]][r["level"]]+=1
            carriers[s["carrier_id"]]["total"]+=1;carriers[s["carrier_id"]]["delayed"]+=s["current_status"]=="Delayed"
            months[s["planned_arrival_utc"][:7]]["total"]+=1;months[s["planned_arrival_utc"][:7]]["delayed"]+=s["current_status"]=="Delayed"
        periods=check_logistics_budget.func(hub);rem=[b["remaining_inr"] for b in periods["budgets"] if b["remaining_inr"] is not None]
        return {"snapshot":SNAPSHOT,"total_shipments":len(ss),"statuses":dict(Counter(s["current_status"] for s in ss)),"risk_distribution":dict(Counter(r["level"] for r in risks)),"high_risk":sum(r["level"] in ("High","Critical") for r in risks),"stock_cover_le_3_count":sum(x["cover_days_at_record"] is not None and x["cover_days_at_record"]<=3 for x in im.values()),"stock_cover_note":"Historical inventory rows at <=3 days (not confirmed live stockout).","budget_remaining_inr":sum(rem) if rem else None,"budget_period":periods["period"],"hubs":[{"hub":k,**v} for k,v in hubs.items()],"carriers":[{"carrier":k,**v} for k,v in sorted(carriers.items())],"monthly":[{"month":k,**v} for k,v in sorted(months.items())],"evidence":["shipments aggregate","inventory aggregate"]+periods["evidence"]}
    return [get_shipment_details,search_shipments,analyze_tracking_events,analyze_carrier_lane_performance,get_disruption_events,assess_order_impact,calculate_stock_cover,find_alternative_sources,check_customs_compliance,estimate_mitigation_cost,check_logistics_budget,search_knowledge_base,prioritize_shipments,validate_evidence,management_overview]
GROUPS={
 "shipment_investigation":{"get_shipment_details","search_shipments","analyze_tracking_events","analyze_carrier_lane_performance","get_disruption_events"},
 "risk_assessment":{"assess_order_impact","check_customs_compliance","prioritize_shipments","validate_evidence","management_overview"},
 "inventory_sourcing":{"calculate_stock_cover","find_alternative_sources"},
 "mitigation":{"estimate_mitigation_cost","check_logistics_budget","search_knowledge_base"}}
