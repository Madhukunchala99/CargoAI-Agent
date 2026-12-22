# Tool contract reference

All operational tools are read-only, typed LangChain tools. All errors become failed observations and are bounded by retries. Required identifiers are validated and queries parameterized. Snapshot is 2026-12-08 UTC. Source IDs are emitted as evidence. Use FastAPI docs for service schemas and build_tools() for actual signatures. Human review uses the separate checkpoint interrupt and approvals API rather than providing the model a write tool.

| Name | Inputs | Source and outputs | Domain |
|---|---|---|---|
| get_shipment_details | shipment_id | shipment, carrier, lane, SKU, delay and conflict | Shipment |
| search_shipments | optional hub,status,carrier_id,lane_id,limit | matching count and capped rows | Shipment |
| analyze_tracking_events | shipment_id | tracking, duplicates, stale, recent events, dwell | Shipment |
| analyze_carrier_lane_performance | shipment_id or carrier/lane | completed sample, late months, transit, carrier alternatives | Shipment |
| get_disruption_events | shipment_id or lane_id | disruption events and overlaps | Shipment |
| assess_order_impact | shipment_id | linked orders, SLA exposure and missing commercial context | Risk |
| calculate_stock_cover | shipment_id or SKU, hub | inventory, cover, projection and staleness | Inventory |
| find_alternative_sources | shipment_id or SKU, hub | transfer candidates, approved suppliers, open POs | Inventory |
| check_customs_compliance | shipment_id | customs stage and handling escalation | Risk |
| estimate_mitigation_cost | shipment_id, optional hypothetical charge days | active INR rates, cost and exclusions | Mitigation |
| check_logistics_budget | optional hub, period | monthly recorded/calculated balance | Mitigation |
| search_knowledge_base | query, optional shipment or carrier/lane/category/mode | Gemini embeddings, FAISS, applicability/exclusions | Mitigation |
| prioritize_shipments | IDs or hub, slots, optional hypothetical budget | risk ranking, escalation, shortlist, cost | Risk |
| validate_evidence | shipment_id | cross-source flags and limitations | Risk |
| management_overview | optional hub | fleet / hub / monthly aggregates, budget | Risk |

Argument validation: shipment IDs must conform to SHPnnnn or explicit Snnn alias. Hub values limited to HUB_W/HUB_S/HUB_N. Limits 1–50 records for search, 0–20 slots, nonnegative hypothetical budget and 0–90 assumed charge days. Missing fields are not treated as confirmed facts. Calculation and retrieval unit tests are in tests/test_requirements.py. SQL errors/remote timeouts yield bounded retry and are available to the planner for alternative investigation; absolute network guarantees depend on service SDK timeouts.
