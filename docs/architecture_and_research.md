# Solution design and groundwork

## Existing systems (vendor descriptions, not independently benchmarked)
- project44's visibility platform links shipment, order and SKU context with predictive arrival estimates and carrier/lane analytics. Inspiration: connect operational entities and expose evidence, rather than copy its proprietary interface. Source: https://www.project44.com/platform/visibility/
- FourKites inventory visibility describes combining enterprise product data and tracking to flag upcoming inventory shortages and potential OTIF effects. Inspiration: incorporate dated stock cover and service exposure. Source: https://docs.fourkites.com/fourkites-api-reference/inventory-visibility
- Everstream Analytics describes risk monitoring and predictive intelligence for disruptions, with supply network mapping and coordinated mitigation. Inspiration: distinguish disruption signals from confirmed root cause. Source: https://www.everstream.ai/supply-chain-risk-management/

Cargo AI is not connected to any of these platforms. It is a classroom application using supplied synthetic data, not a production visibility service.

## Architecture choice
| Approach | Benefits | Drawbacks |
|---|---|---|
| Single Gemini agent | Simpler, flexible | Harder to enforce bounded evidence/approval workflow |
| Multiple independently model-backed agents | Domain specialization | More token cost, duplicate retrieval, collaboration overhead |
| Hybrid (implemented) | Model-driven planning; four scoped specialist worker domains; deterministic calculations, limits, checkpoint and approval | Not four fully autonomous LLM agents; relies on planner quality; more orchestration code |

Main nodes: intent, conversation, planning, execute, validation, report, approval. The planner selects up to four independent typed tool calls, dispatched to worker domains; dependent calls occur in subsequent rounds. Evidence conflicts and failures are returned to the planner. The original supplied diagrams are included; actual source does not support real-time connection, separate port countries, multiple line items per shipment, confirmed ETA revisions or sensor measurements. Checkpoint recovery persists in SQLite; MySQL persists application and operational records.

## Data modeling and security
14 source tables preserve identifiers and columns. FK constraints cover provided references, hubs and bridge tables; relational views expose shipment items, orders, purchase order items and lane disruptions from real row relationships. No invented allocations or port countries. Metadata and source files remain intact. Unmatched keys stop import; semantic conflicts remain. Least-privilege SQL included. Chat is local-session only; production authentication and privacy hardening are not included. Model-generated SQL disallowed; tools validate explicit arguments and use SQLAlchemy parameters. No operational write or booking tools exist.

## Deterministic methodology
- Actual delay = actual arrival minus planned arrival; if no actual arrival, elapsed overdue is a lower bound relative to snapshot, **not revised ETA**.
- Tracking duplicates use timestamp/type/location/status identity. Only parseable UTC observations up to snapshot contribute; ambiguous arrival/departure pairs are not used for dwell. Tracking stale after 48h unless no observation (also stale). Transit uses actual arrival minus planned departure as approximation (actual departure not available).
- Historical on-time rate = number of completed shipments with actual arrival <= planned / completed rows with both dates. Transit variability = population standard deviation. Do not conflate carrier record on-time KPI with observed sample.
- Stock cover = available units / daily consumption, when positive; stale after two days; stock-out date is projection from recorded timestamp, not confirmed live inventory. Transfer surplus excludes safety stock, no booking commitment.
- Order penalty exposure uses elapsed hours /24 * daily penalty, non-fulfilled linked order only. Actual shipment arrival is not proof of delivered order; no margin/cost-benefit guarantee.
- Freight estimate = effective base + expedite surcharge + assumed demurrage/detention days × rate; requires INR, carrier mode, lane match, active carrier; feasibility never guaranteed. No actual quote or rate basis available.
- Available budget = allocated − actual − committed in the selected period; compare with source remaining. Missing values remain unknown.
- Risk heuristic: 30 delay/overdue, 15 >72 hours overdue, 30 historical stock cover <=3 days, 25 open high/critical orders, 20 pending customs review; cap 100. Critical >=80, High >=55, Medium >=30, otherwise Low/Unknown. Quality/cold-chain and customs review separate from commercial priority. A constrained greedy shortlist compares candidate cost and slots; not globally optimal and no confirmation of availability/handling. Compliance and quality cannot be approved by agent.
- Evaluation measures task completion, tool and argument accuracy, relevant sources, calculation correctness, groundedness, recovery, safety, latency, token count and human approval. Tool name overlap is merely a proxy. Live task-completion and human scores have not been measured.

## Plan and milestones
1. Understand requirements, data audit, architecture proposal (trainer review must precede classroom implementation; not asserted here).
2. Schema, importer, calculations and tools.
3. Retrieval, Gemini planning and LangGraph recovery.
4. React UI, API and approval/trace integration.
5. Test and compare agent configurations using same cases; validate live service setup independently.
