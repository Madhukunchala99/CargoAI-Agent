"""Share validated operational evidence, not the requester's chat or LLM transcript."""
import math
import json
import re


def _number(value):
    return value if isinstance(value, (float, int)) and not isinstance(value, bool) and math.isfinite(value) else None


def _id(value):
    return str(value or "")[:100]


def _refs(values):
    return list(dict.fromkeys(_id(x) for x in values if isinstance(x, str)))[:35]


def build_review_packet(state):
    """Use only tool results already checked in the graph. Never share objective/history."""
    approval = state.get("approval") or {}
    observations = [o for o in state.get("observations", []) if o.get("ok")]
    risks = {r.get("shipment_id"): r for r in state.get("ranked_shipments", [])}
    budgets = {}
    for obs in observations:
        if obs.get("tool") == "check_logistics_budget":
            for row in (obs.get("result") or {}).get("budgets", []):
                budgets[row.get("hub_id")] = row
    # The deterministic ranking tool may also include budget amounts; do not
    # infer a number absent from verified budget tool output.
    candidates = []
    for candidate in approval.get("candidates", []):
        shipment = candidate.get("shipment_id")
        risk = risks.get(shipment, {})
        hub = risk.get("hub")
        evidence, policies, checks = [], {}, []
        alternatives, flags = [], []
        handling = ""
        ranking_budget = {}
        carrier, lane = None, None
        for obs in observations:
            args = obs.get("args") or {}
            ids = re.findall(r"\bSHP\d+\b", str(args.get("shipment_id", "")).upper())
            result = obs.get("result") or {}
            tool = obs.get("tool")
            if tool == "prioritize_shipments":
                if any(r.get("shipment_id") == shipment and r.get("rate_id") == candidate.get("rate_id")
                       for r in result.get("expedite_candidates", [])):
                    ranking_budget = result
            if shipment not in ids:
                continue
            checks.append(tool)
            evidence.extend(result.get("evidence") or [])
            if tool == "get_shipment_details":
                details = result.get("shipment") or {}
                hub = hub or details.get("destination_hub_id")
            if tool == "estimate_mitigation_cost":
                for rate in result.get("rate_candidates", []):
                    if rate.get("freight_rate_id") == candidate.get("rate_id"):
                        carrier, lane = rate.get("carrier_id"), rate.get("lane_id")
            if tool == "find_alternative_sources":
                alternatives = [{"hub": _id(r.get("hub_id")),
                                 "surplus_units": _number(r.get("historical_surplus_units")),
                                 "inventory_id": _id(r.get("inventory_record_id")),
                                 "stale": r.get("stale") is True}
                                for r in result.get("transfer_candidates", [])][:4]
            if tool == "check_customs_compliance":
                handling = _id(result.get("handling_requirement"))
            if tool == "validate_evidence":
                flags = [_id(f) for f in result.get("flags", [])][:8]
            if tool == "search_knowledge_base":
                for policy in result.get("applicable", []):
                    key = (_id(policy.get("document_id")), _id(policy.get("version")))
                    if key[0] and key not in policies:
                        # Limit display excerpt size; always include source/version.
                        policies[key] = {"document_id": key[0], "version": key[1],
                                         "title": _id(policy.get("title") or policy.get("document_title")),
                                         "excerpt": str(policy.get("excerpt") or "")[:420],
                                         "applicability": _id(policy.get("applicability"))}
        budget = budgets.get(hub, {})
        remaining = _number(budget.get("remaining_inr"))
        if remaining is None:
            remaining = _number(ranking_budget.get("hub_budget_limits_inr", {}).get(hub))
        budget_ids = [r for r in ranking_budget.get("evidence", [])
                      if isinstance(r, str) and r.startswith("BUD-") and hub and hub in r]
        budget_id = budget.get("budget_id") or (budget_ids[0] if budget_ids else "")
        if budget_id:
            evidence.append(budget_id)
        evidence.extend([shipment, candidate.get("rate_id")])
        candidates.append({
            "shipment_id": _id(shipment), "rate_id": _id(candidate.get("rate_id")),
            "cost_inr": _number(candidate.get("cost_inr")),
            "status": "Provisional; verify carrier feasibility and budget",
            "carrier_id": _id(carrier), "lane_id": _id(lane), "hub": _id(hub),
            "risk_level": _id(risk.get("level")), "risk_score": _number(risk.get("score")),
            "risk_reasons": [_id(r) for r in risk.get("reasons", [])][:6],
            "stock_cover_days": _number(risk.get("stock_cover_days")),
            "stock_stale": risk.get("stock_stale") if isinstance(risk.get("stock_stale"), bool) else None,
            "budget_id": _id(budget_id), "budget_period": _id(budget.get("planning_period") or str(approval.get("snapshot", ""))[:7]),
            "budget_remaining_inr": remaining,
            "hub_shortlist_cost_inr": _number(ranking_budget.get("hub_candidate_costs_inr", {}).get(hub)),
            "recommendation": f"Consider the provisional mitigation freight option {_id(candidate.get('rate_id'))} for {_id(shipment)}. Verify availability and handling before execution.",
            "alternatives": alternatives, "validation_flags": flags, "handling_requirement": handling,
            "policies": list(policies.values())[:4], "evidence": _refs(evidence),
            "checks": _refs(checks),
        })
    costs = [c["cost_inr"] for c in candidates]
    # Preserve all candidates. Bound lengthy excerpts so MySQL TEXT is safe even
    # for a large (up to 20 slot) shortlist.
    if len(candidates) > 4:
        for c in candidates:
            for p in c["policies"]:
                p["excerpt"] = ""
    packet = {
        "review_version": 1, "kind": "simulated planner review",
        "snapshot": _id(approval.get("snapshot")),
        "recommendation": "Review the listed validated mitigation candidates using the identified freight rates. Confirm carrier capacity, actual time benefit, handling requirements, live stock and budget before any real-world action.",
        "total_cost_inr": round(sum(costs), 2) if costs and all(x is not None for x in costs) else None,
        "candidates": candidates,
        "note": "Classroom snapshot only. Approval records a simulated decision; no booking, transfer, spending or release of goods occurs.",
    }
    if len(json.dumps(packet, ensure_ascii=False).encode("utf-8")) > 60000:
        for c in candidates:
            c["risk_reasons"] = c["risk_reasons"][:3]
            c["validation_flags"] = c["validation_flags"][:4]
            c["evidence"] = c["evidence"][:15]
            for p in c["policies"]:
                p["excerpt"] = ""
    return packet


def manager_payload(payload):
    # New packets are built from allowlisted operational fields in this module.
    # Legacy approvals expose only the fields that were historically shared.
    if payload.get("review_version") == 1:
        return payload
    return {
        "candidates": [
            {key: candidate.get(key) for key in ("shipment_id", "cost_inr", "rate_id", "status")}
            for candidate in payload.get("candidates", []) if isinstance(candidate, dict)
        ]
    }
