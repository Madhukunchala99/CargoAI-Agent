# Disruption Response Playbook

**Document ID:** KBDOC005  
**Version:** 1.0  
**Document Type:** Disruption Response Playbook  
**Source:** Synthetic Classroom Material  
**Project:** Cargo AI – Agentic Supply Chain Risk Intelligence and Decision Support System

---

## 1. Purpose

This document establishes a structured process for identifying, investigating, assessing and responding to supply-chain disruptions.

It guides Cargo AI in investigating shipment delays and operational interruptions by combining evidence from shipment records, tracking events, carrier information, transportation lanes, weather and disruption records, customer orders, inventory and logistics budgets.

The objective is to support evidence-based decisions that reduce shipment delays, production interruptions, stock-out exposure, customer-service impact and unnecessary logistics expenditure.

Cargo AI provides decision support. It does not independently execute consequential logistics or commercial decisions.

This document provides synthetic classroom guidance and does not represent a live emergency response procedure.

## 2. Scope

This playbook applies to disruptions involving:

- Shipment delays.
- Port congestion.
- Severe weather.
- Road closures.
- Labour actions.
- Customs system delays.
- Flight capacity constraints.
- Carrier operational issues.
- Missing or unreliable tracking information.
- Inventory shortages.
- Supplier delivery delays.
- Transportation capacity limitations.
- Conflicting operational information.
- Unexpected logistics cost increases.

It supports all three Cargo AI operational hubs:

- **Hub W – Mumbai Gateway:** Imported electronic components and machinery parts.
- **Hub S – Chennai:** Automotive parts, export consignments and domestic road transportation.
- **Hub N – Delhi NCR:** Regional distribution, consumer goods and temperature-sensitive products.

The response process should consider the transportation mode, affected hub, shipment priority and associated business requirements.

## 3. Disruption Identification

The first step is to identify the disruption and determine which shipments or operational activities may be affected.

Cargo AI should establish:

- Shipment ID.
- Shipment origin.
- Shipment destination.
- Current transportation mode.
- Carrier ID.
- Lane ID.
- Current shipment status.
- Last tracking observation.
- Disruption location.
- Disruption event type.
- Event start and end time.
- Source of disruption information.

The system must identify the relationship between the shipment and the reported disruption.

A disruption in the same city or region does not automatically prove that a particular shipment is affected.

The shipment's actual route, relevant location and event time window must be considered.

## 4. Disruption Classification

Disruptions should be classified to support investigation and prioritisation.

### 4.1 Transportation Disruptions

Examples:

- Carrier delay.
- Road closure.
- Port congestion.
- Flight capacity constraint.
- Transportation equipment unavailability.
- Missed transportation connection.

### 4.2 Environmental Disruptions

Examples:

- Severe rainfall.
- Flooding.
- Extreme weather.
- Adverse operating conditions.
- Weather-related transportation restrictions.

### 4.3 Operational Disruptions

Examples:

- Labour action.
- Loading delays.
- Unloading delays.
- Hub congestion.
- Warehouse processing delays.
- Vehicle breakdown.

### 4.4 Customs and Compliance Disruptions

Examples:

- Documentation queries.
- Customs system delays.
- Missing certificates.
- Classification review.
- Pending regulatory clearance.

Cargo AI must distinguish between a transportation delay and a compliance-related hold.

It must not recommend bypassing mandatory compliance procedures.

### 4.5 Information and Visibility Disruptions

Examples:

- Missing tracking updates.
- Stale tracking information.
- Duplicate observations.
- Conflicting shipment statuses.
- Incorrect timestamps.
- Unavailable external information sources.

An information gap is not automatically proof of a physical shipment delay.

## 5. Evidence Collection

Cargo AI should collect relevant evidence from multiple sources before identifying a likely disruption cause.

### 5.1 Shipment Evidence

Retrieve:

- Shipment identity.
- Origin and destination.
- Carrier.
- Lane.
- Transport mode.
- Planned departure and arrival.
- Actual movement observations.
- Current status.
- Product and shipment references.

### 5.2 Tracking Evidence

Examine:

- Latest tracking event.
- Event timestamp.
- Event location.
- Event type.
- Event status.
- Source timezone.
- Observation quality.
- Duplicate records.
- Missing update periods.
- Conflicting event sequences.

Tracking events must be evaluated using their timestamps rather than relying on the original CSV row order.

The system must distinguish the shipment master status from tracking event status.

Different status fields may describe different aspects of the transportation process and must not be assumed to be identical.

### 5.3 Carrier Evidence

Review:

- Carrier identity.
- Supported transportation modes.
- Applicable carrier records.
- Carrier advisories, where available.
- Historical carrier performance.
- Relevant contract or SLA information.

A carrier-mode mismatch must be flagged and investigated rather than silently corrected.

### 5.4 Lane and Port Evidence

Review:

- Shipment lane.
- Origin and destination.
- Applicable port or transportation location.
- Historical transit duration.
- Relevant route restrictions.
- Lane performance information.

### 5.5 Weather and Disruption Evidence

Collect:

- Event ID.
- Event type.
- Severity.
- Event location.
- Affected lane, where recorded.
- Event start time.
- Event end time.
- Information source.
- Last update time.

The system must check whether the event overlaps with the shipment's route and relevant transportation period.

### 5.6 Customer and Order Evidence

Review:

- Affected customer orders.
- Order quantity.
- Customer priority.
- Committed delivery date.
- Order status.
- SLA information.
- Documented penalty terms.

An order should not be assumed to have incurred an actual penalty when the available data does not establish the actual delivery delay and applicable contractual conditions.

## 6. Confirmed Observations vs Possible Causes

One of the most important principles of disruption investigation is separating observed facts from explanations that still require verification.

Cargo AI should classify investigation findings into the following categories.

| Evidence classification | Meaning |
|---|---|
| Confirmed observation | Directly supported by reliable records. |
| Corroborated finding | Supported by multiple relevant sources. |
| Possible cause | A plausible explanation that requires additional verification. |
| Conflicting evidence | Sources provide inconsistent information. |
| Unknown | Required information is unavailable. |
| Unsupported claim | No sufficient evidence supports the statement. |

### Example

Suppose a shipment has not received a tracking update for an extended period.

**Confirmed observation:** No new tracking observation is available after the recorded timestamp.

**Possible cause:** The shipment may be delayed, or the tracking device or data feed may be unavailable.

**Unknown:** The shipment's actual physical location.

Cargo AI must not report that the shipment is physically delayed at a specific location unless reliable evidence supports that conclusion.

## 7. Evidence Quality and Reliability

Not all information sources have equal reliability.

Cargo AI should evaluate:

- Source authority.
- Timestamp accuracy.
- Data completeness.
- Document version.
- Document effective date.
- Information freshness.
- Applicability to the shipment.
- Consistency with other evidence.

### 7.1 Conflicting Evidence

If two sources provide different shipment statuses, the system should:

1. Preserve both observations.
2. Identify their source and timestamps.
3. Check whether they describe different stages.
4. Examine whether either observation is stale.
5. Identify the most authoritative applicable source.
6. Report unresolved conflicts.
7. Escalate when the conflict affects an important decision.

The system must not silently discard conflicting evidence.

### 7.2 Missing Evidence

If information is unavailable, Cargo AI should explicitly report the gap.

Examples:

- Current carrier capacity unavailable.
- Actual arrival timestamp missing.
- Alternative route not verified.
- Contract applicability uncertain.
- Inventory information outdated.
- Customer delivery confirmation missing.

Unknown information must not be converted into a confirmed fact.

## 8. Disruption Impact Assessment

After collecting evidence, Cargo AI should determine the potential operational and commercial impact.

The assessment should cover four major areas.

### 8.1 Shipment Impact

Consider:

- Expected delivery delay.
- Time since the last reliable observation.
- Transportation stage.
- Current disruption exposure.
- Expected arrival uncertainty.
- Shipment priority.

### 8.2 Inventory Impact

Consider:

- On-hand quantity.
- Reserved quantity.
- Available quantity.
- Incoming purchase orders.
- Expected replenishment.
- Consumption or demand information, where available.
- Inventory requirements at the affected hub.

Available Quantity = On-hand Quantity − Reserved Quantity

Where reliable daily demand information exists:

Stock Cover (Days) = Available Inventory / Average Daily Demand

If average daily demand is unavailable, Cargo AI must not invent a stock-cover figure.

It may still report available inventory and clearly state that stock cover cannot be calculated.

### 8.3 Customer Impact

Consider:

- Affected customer orders.
- Customer priority.
- Committed delivery dates.
- Potential SLA exposure.
- Quantity affected.
- Partial-delivery possibilities.
- Customer-service resource requirements.

Cargo AI should distinguish potential SLA exposure from a confirmed contractual penalty.

### 8.4 Operational Impact

Consider:

- Production requirements.
- Hub capacity.
- Available transportation resources.
- Supplier replenishment.
- Inventory transfers.
- Handling constraints.
- Additional logistics expenditure.

## 9. Risk Prioritisation

Cargo AI should prioritise disruptions based on their actual business impact, urgency, safety implications and evidence quality.

Possible assessment factors include:

- Safety and product-handling concerns.
- Compliance exposure.
- Production interruption risk.
- Customer-service impact.
- Inventory shortage risk.
- Delivery-window exposure.
- Financial impact.
- Duration and severity of disruption.
- Availability of mitigation alternatives.

### 9.1 Safety and Compliance Priority

Safety and compliance concerns require immediate escalation to qualified personnel.

Examples include:

- Suspected temperature excursions.
- Damaged or compromised cargo.
- Regulatory holds.
- Missing mandatory documentation.
- Unresolved customs issues.

Cargo AI must not independently approve the release or use of potentially compromised goods.

### 9.2 Resource-Constrained Prioritisation

Where mitigation resources are limited, the system should consider:

- Available expedite slots.
- Available customer-service coordinators.
- Shipment business impact.
- Customer priority.
- Delivery urgency.
- Safety and compliance concerns.

The system should explain why one shipment is prioritised over another.

It must not assume that all high-priority shipments can receive the same mitigation resource.

## 10. Mitigation Options

Cargo AI may compare mitigation alternatives based on the verified operational situation.

Possible options include:

### 10.1 Expedited Transportation

Consider air freight or another expedited service where urgency justifies additional cost.

Validate:

- Carrier capability.
- Route availability.
- Cargo restrictions.
- Handling requirements.
- Capacity.
- Transit time.
- Incremental cost.
- Available budget.

### 10.2 Alternative Route

Evaluate an alternative transportation route when the existing route is affected.

Validate:

- Lane applicability.
- Route availability.
- Carrier suitability.
- Transit time.
- Restrictions.
- Vehicle or cargo capacity.
- Cost.
- Delivery impact.

### 10.3 Inventory Transfer

Consider moving available inventory from another hub.

Check:

- Available inventory.
- Reserved quantity.
- Required quantity.
- Source-hub operational requirements.
- Destination-hub demand.
- Transfer transportation availability.
- Transfer cost.
- Delivery time.

An inventory transfer must not create an unacceptable shortage at the source hub.

### 10.4 Alternative Sourcing

Evaluate alternative suppliers only when their approval status, SKU compatibility, lead time, capacity and relevant procurement restrictions are verified.

Conditional suppliers must not be presented as fully approved suppliers.

### 10.5 Partial Delivery

Where appropriate, assess whether a partial shipment or partial customer-order fulfilment could reduce business impact.

Check:

- Quantity available.
- Customer requirements.
- Delivery commitment.
- Additional transportation cost.
- Commercial implications.
- Customer approval requirements.

Cargo AI must not independently commit a partial-delivery arrangement.

## 11. Mitigation Cost and Budget Assessment

Every proposed mitigation option should be evaluated financially.

Potential cost components include:

- Additional freight charges.
- Expedited transportation charges.
- Alternative route expenses.
- Inventory transfer costs.
- Handling costs.
- Demurrage or detention charges, where applicable and documented.
- Contractual penalties, where verified.
- Other approved or estimated expenses.

The system should compare each mitigation option against the relevant baseline.

Incremental Mitigation Cost = Estimated Mitigation Cost − Baseline Cost

Available Budget = Allocated Budget − Actual Expenditure − Committed Costs

The system should identify:

- Estimated total cost.
- Incremental cost.
- Available budget.
- Budget sufficiency.
- Unverified cost components.
- Required financial approval.

A mitigation option must not be described as approved simply because it fits within the available budget.

## 12. Mitigation Comparison Framework

Cargo AI should compare feasible alternatives before presenting a recommendation.

| Factor | Questions |
|---|---|
| Feasibility | Is the option operationally possible? |
| Availability | Is capacity or inventory verified? |
| Transit time | How quickly can the requirement be fulfilled? |
| Cost | What is the estimated expenditure? |
| Budget | Is sufficient budget available? |
| Inventory | Will the option affect stock availability? |
| Customer impact | Does it reduce delivery risk? |
| Compliance | Are all required controls satisfied? |
| Safety | Are product-handling requirements met? |
| Approval | Who must authorise the action? |

The system should clearly distinguish:

- Feasible and verified options.
- Potential options requiring confirmation.
- Options that are currently unavailable.
- Options that cannot be evaluated due to missing information.

## 13. Disruption Investigation Workflow

Cargo AI should follow this end-to-end process.

**Step 1 – Identify the affected shipment**

Retrieve shipment, carrier, lane, transportation mode and destination information.

**Step 2 – Identify the disruption**

Determine the reported disruption type, location and relevant time window.

**Step 3 – Collect tracking evidence**

Retrieve shipment events and investigate missing, duplicate, stale or conflicting observations.

**Step 4 – Collect carrier and route evidence**

Validate carrier capability, lane applicability and relevant transportation information.

**Step 5 – Collect disruption evidence**

Examine weather, road, port, customs and other relevant disruption records.

**Step 6 – Validate evidence**

Separate confirmed observations from possible causes, conflicts and unknowns.

**Step 7 – Identify affected orders**

Retrieve associated customer orders and delivery commitments.

**Step 8 – Assess inventory exposure**

Evaluate available inventory, reserved quantities, incoming replenishment and stock cover where demand information exists.

**Step 9 – Assess business impact**

Determine customer, production, financial and operational consequences.

**Step 10 – Prioritise risks**

Consider safety, compliance, urgency, production impact, customer commitments and available resources.

**Step 11 – Compare mitigation options**

Evaluate transportation, inventory, sourcing and partial-delivery alternatives.

**Step 12 – Calculate financial impact**

Estimate additional cost and compare it with the relevant available budget.

**Step 13 – Prepare the investigation report**

Document evidence, assumptions, unresolved issues, options and recommended next steps.

**Step 14 – Escalate for approval**

Send consequential decisions to authorised logistics, finance, compliance or quality personnel.

## 14. Example Disruption Investigation

Consider a hypothetical sea-freight shipment transporting electronic components to Hub W.

The shipment is delayed, and the delay may affect an upcoming assembly requirement.

Cargo AI should:

1. Retrieve the shipment's origin, destination, carrier and lane.
2. Review tracking events and identify the latest reliable observation.
3. Check whether the shipment's route includes the reported port.
4. Review relevant port congestion and weather records.
5. Validate the event location and time window.
6. Check carrier capability and applicable contract information.
7. Retrieve affected customer orders and delivery commitments.
8. Review available inventory and incoming purchase orders.
9. Assess the potential production impact.
10. Compare expedited transportation, alternative routes and inventory transfer options.
11. Estimate additional costs and compare them with the available budget.
12. Identify unknowns and conflicting evidence.
13. Prepare a risk assessment and mitigation recommendation.
14. Escalate the decision for human approval.

The system must not conclude that port congestion caused the delay unless supporting evidence connects the event to the shipment.

## 15. Dynamic Replanning and Failure Handling

Disruption investigations may encounter unavailable tools, changing information and contradictory evidence.

Cargo AI should support controlled investigation recovery.

### 15.1 Tool Failure

If a data source or external tool is unavailable:

- Record the failed operation.
- Preserve the available investigation state.
- Apply bounded retries where appropriate.
- Use an alternative verified source if available.
- Mark missing evidence.
- Continue only with tasks that do not depend on unavailable information.
- Escalate if the missing information prevents a safe or reliable recommendation.

### 15.2 Contradictory Information

If a new source contradicts an earlier observation:

- Preserve both results.
- Compare timestamps and source authority.
- Re-evaluate the affected assumptions.
- Update the investigation state.
- Recalculate the impact where necessary.
- Report unresolved conflicts.

### 15.3 Replanning

The agent may revise its investigation plan when:

- A new disruption is identified.
- A mitigation option becomes unavailable.
- A new tracking observation changes the risk assessment.
- Budget constraints prevent a proposed action.
- A required data source becomes unavailable.

Replanning must remain within approved system boundaries.

Repeated tool failures must not result in unlimited retries or unsupported conclusions.

## 16. Agent Responsibilities and Restrictions

### Shipment Investigation Agent

Responsible for:

- Shipment identification.
- Tracking analysis.
- Carrier and lane validation.
- Disruption evidence collection.
- Source and timestamp checks.
- Investigation of conflicting information.

### Risk Assessment Agent

Responsible for:

- Shipment risk evaluation.
- Inventory and stock-out exposure.
- Customer and production impact.
- Safety and compliance escalation.
- Risk prioritisation.

### Inventory & Sourcing Agent

Responsible for:

- Inventory availability analysis.
- Stock-cover calculation where data permits.
- Purchase-order investigation.
- Approved supplier verification.
- Alternative sourcing and transfer evaluation.

### Mitigation Planning Agent

Responsible for:

- Mitigation option comparison.
- Transportation cost assessment.
- Budget evaluation.
- Resource and capacity constraint analysis.
- Recommendation preparation.
- Human approval escalation.

### Prohibited Actions

No agent may:

- Book or reroute shipments automatically.
- Cancel or modify purchase orders.
- Approve additional expenditure.
- Release goods under customs hold.
- Declare temperature-sensitive goods safe or unsafe.
- Recommend unverified suppliers as approved.
- Bypass safety or compliance requirements.
- Send external customer commitments without authorisation.
- Present assumptions as confirmed facts.

## 17. Escalation Conditions

Immediate or priority human escalation is required when:

- A potential product safety issue is identified.
- Temperature-sensitive cargo has a suspected excursion.
- Customs or regulatory compliance remains unresolved.
- A shipment has a high production impact.
- Important customer delivery commitments are at risk.
- Inventory availability is insufficient.
- No verified mitigation option is available.
- A proposed mitigation exceeds the available budget.
- Carrier or route evidence is contradictory.
- A critical information source is unavailable.
- A decision requires a change to transportation, procurement or commercial commitments.

The escalation report should include:

- Shipment ID.
- Affected hub.
- Lane and carrier.
- Disruption type.
- Location and time window.
- Confirmed observations.
- Possible causes.
- Conflicting evidence.
- Affected customer orders.
- Inventory and stock-cover information.
- Operational exposure.
- Proposed mitigation options.
- Estimated costs.
- Budget impact.
- Unresolved risks.
- Required decision-maker and approval status.

## 18. Key Decision Principles

1. Identify the affected shipment, lane, location and time window.
2. Collect tracking, carrier, port, weather and order evidence.
3. Separate confirmed observations from possible causes.
4. Validate evidence using source authority, timestamp and applicability.
5. Quantify stock cover only when reliable demand information is available.
6. Assess customer, production and operational impact.
7. Prioritise safety and compliance concerns.
8. Compare only feasible mitigation options.
9. Document assumptions, unknowns and unresolved evidence conflicts.
10. Evaluate additional costs against the available budget.
11. Preserve investigation state during tool failures and replanning.
12. Escalate safety, compliance and unresolved high-impact risks.
13. Require human approval before consequential operational or commercial actions.

## 19. Document Limitations

This document provides synthetic classroom guidance for supply-chain disruption investigation and decision support.

It does not establish live carrier conditions, actual port operations, current weather restrictions, confirmed route availability, real-time inventory, approved mitigation expenditure or authorised operational decisions.

All recommendations must be supported by applicable, current and verified information.

**End of Document – Disruption Response Playbook**