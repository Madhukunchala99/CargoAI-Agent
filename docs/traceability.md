# Requirement traceability

Implemented components and validation scope; live Gemini/MySQL and RAG integration remain to be verified by the operator.

| Requirement | Implementation / verification |
|---|---|
| FR01–02 | Structured Gemini route, clarification, normal-chat path; scripted route tests |
| FR03–05 | Gemini bind_tools planning; multiple batches, observation-based plan update; scripted dynamic batches |
| FR06–08 | SQLAlchemy repository and shipment/tracking/history tools; source-backed tests |
| FR09–10 | Gemini embeddings + FAISS + metadata/date/mode checks; applicability tests, live embeddings unverified |
| FR11–14 | Python risk, stock, sourcing, costs and budget/slot constraints; deterministic tests |
| FR15–17 | Independent tool-call batches, conditional graph branches; scripted graph tests |
| FR18–20 | Thread-specific history, SQLite checkpoint and recovery; restart test |
| FR21 | Evidence flags, conflicting/missing observations; tests |
| FR22 | LangGraph interrupt and resume, token-protected simulated reviews, rejection replanning; checkpoint and graph tests |
| FR23–24 | Bounded retries, timeout configuration, duplicate prevention, step limits; failure tests |
| FR25–26 | Structured report, controlled source IDs, summary and evidence; citation filtering test (not full factual verification) |
| FR27 | Graph events, DB audit log and optional LangSmith traces; local event tests |
| FR28 | 30 named test cases plus integration tests and comparative live evaluation script; live rubric unmeasured |

## Business scenario limitations

| Scenario | Coverage | Important gap |
|---|---|---|
| 1 | Tracking, carrier/lane, disruption, orders, inventory, policy | No revised ETA history or confirmed cause |
| 2 | Historical observed delay, transit, carrier/lane | No corrective-action history |
| 3 | Explicit S001–S005 alias, two slots and coordinators, independent escalations | Narrative may differ from actual records; no actual excursion readings |
| 4 | Same-SKU historical stock, suppliers, POs, compatibility | MOQ and actual capacity/stock/transfer ETA not recorded |
| 5 | INR 500000 hypothetical constraint and shortlist | No optimization guarantee or confirmed quote |
| 6 | Estimated freight vs prorated SLA exposure | No margin or actual delivery promise |
| 7 | Metadata applicability, dates and routing mode | All provided document versions are 1.0; outdated fixture tests, no conflicting versions in source |
| 8 | Missing/stale/duplicate/conflict checks | No device telemetry or vessel schedule |
| 9 | Retry/alternate call/validation/replan; scripted failure tests | No live port advisory feed |
| 10 | Multi-hub aggregates and prioritization | No live operational costs; only provided snapshot |
