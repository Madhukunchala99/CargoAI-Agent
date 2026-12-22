# Customer SLA and Penalty Policy

**Document ID:** KBDOC012  
**Version:** 1.0  
**Document Type:** Customer Policy  
**Source:** Synthetic Classroom Material  
**Project:** Cargo AI – Agentic Supply Chain Disruption and Shipment Risk Intelligence System

---

## 1. Purpose

This document establishes the procedure for reviewing customer delivery commitments, service-level agreements (SLAs) and potential contractual penalty exposure.

It guides Cargo AI in identifying applicable customer terms, validating committed delivery dates, assessing shipment and order status, estimating potential service exposure and supporting mitigation decisions.

The objective is to ensure that customer-service commitments are evaluated using accurate, applicable and sufficiently supported information.

Cargo AI must distinguish between a potential SLA breach and a confirmed contractual penalty.

This document is synthetic classroom guidance. It does not establish actual customer contracts, legal interpretations or enforceable penalty obligations.

## 2. Scope

This policy applies to customer orders and shipment commitments across all three Cargo AI hubs:

- **Hub W – Mumbai Gateway:** Imported electronic components and machinery parts.
- **Hub S – Chennai:** Automotive components, export consignments and domestic transportation.
- **Hub N – Delhi NCR:** Regional distribution, consumer goods and temperature-sensitive products.

It applies when:

- A shipment may miss its committed delivery date.
- A customer order is delayed.
- A shipment ETA has been revised.
- Multiple orders depend on one shipment.
- Partial fulfilment is being considered.
- A potential SLA penalty must be estimated.
- Expedite or rerouting costs conflict with service commitments.
- Management requires a customer-service risk report.

## 3. Definition of Service-Level Agreement

A Service-Level Agreement is an agreement that defines service expectations between an organisation and its customer.

Depending on the applicable contract, it may define:

- Committed delivery dates.
- Delivery performance requirements.
- Service availability.
- Shipment visibility requirements.
- Delivery-window conditions.
- Exception handling.
- Penalty clauses.
- Exclusions and permitted exceptions.
- Customer notification requirements.
- Dispute or claim procedures.

Cargo AI must retrieve the actual applicable terms before interpreting an SLA.

A general policy document or historical order record must not be treated as a replacement for an authoritative customer agreement.

## 4. Customer and Order Identification

Before evaluating a customer-service risk, Cargo AI must establish the relationship between the customer, order, product and shipment.

Relevant information includes:

- Customer ID.
- Customer name.
- Order ID.
- Shipment ID.
- SKU ID.
- Product description.
- Ordered quantity.
- Order date.
- Order status.
- Customer priority.
- SLA ID.
- Committed delivery date.

### 4.1 Relationship Validation

The system should verify:

1. The customer is correctly associated with the order.
2. The order references the correct shipment.
3. The product SKU matches the order requirement.
4. The shipment and order relationship is valid.
5. The SLA reference exists.
6. The applicable delivery commitment can be identified.

If the order, shipment, SKU or customer references conflict, Cargo AI must flag the discrepancy.

It must not silently select one conflicting record.

## 5. SLA Version and Applicability Validation

An SLA must be applicable to the customer, product, order and relevant service period.

Cargo AI should verify:

- SLA identifier.
- Customer applicability.
- Product or service applicability.
- Contract version.
- Effective date.
- Expiry date, where available.
- Relevant delivery commitment.
- Applicable penalty clause.
- Source authority.

### 5.1 Version Validation

Where multiple SLA versions exist, the system should identify which version applies to the relevant order or contractual period.

The latest document is not automatically the applicable document.

The applicable version must be established using its effective date, contractual scope and authorised source.

### 5.2 Missing SLA Version

If the applicable SLA version cannot be identified, the system must report the limitation.

It must not apply an arbitrary penalty rate or assume that the newest available terms govern the order.

### 5.3 Conflicting Terms

If the order record and contractual document contain conflicting delivery commitments or penalty terms, Cargo AI must:

1. Preserve both values.
2. Identify their respective sources.
3. Check version and effective-date information.
4. Identify the conflict.
5. Escalate to the authorised commercial or contract-management team.

## 6. Committed Delivery Date Validation

The committed delivery date is a key reference for assessing potential service exposure.

Cargo AI should retrieve the committed delivery date from the applicable order and verify its source.

It should also review:

- Order creation date.
- Original delivery commitment.
- Approved revised delivery commitment, if available.
- Latest shipment ETA.
- Actual delivery evidence, where available.
- Relevant time zone.
- Applicable delivery-window conditions.

### 6.1 Original and Revised Commitments

The system should distinguish between:

- Original committed delivery date.
- Proposed revised delivery date.
- Approved revised delivery date.
- Latest estimated arrival.
- Actual delivery date.

A revised ETA does not automatically change the contractual delivery commitment.

Only an authorised and documented amendment should be treated as a revised contractual commitment.

### 6.2 Timezone Validation

Delivery commitments and tracking timestamps may use different time zones.

Cargo AI should normalise timestamps for comparison while preserving the original values and timezone information.

A timezone mismatch must not be interpreted as a confirmed SLA breach.

## 7. Shipment Status and Delivery Evidence

Cargo AI must determine whether the associated shipment has been delivered and whether reliable delivery evidence exists.

Relevant evidence may include:

- Shipment master status.
- Latest tracking event.
- Tracking event timestamp.
- Delivery confirmation.
- Proof of delivery, where available.
- Actual arrival timestamp.
- Customer receiving confirmation, where available.

### 7.1 Shipment Status Limitations

The shipment master status and tracking event status may represent different operational concepts.

Cargo AI must not assume that a status such as Completed in a tracking event necessarily proves contractual delivery completion.

It should verify the event type, timestamp and supporting delivery evidence.

### 7.2 Missing Actual Delivery Date

If actual delivery information is unavailable, the system must not invent it.

A potential delay may be identified from the latest available ETA, but the final delivery outcome remains unconfirmed.

The system should distinguish:

- Delivered with supporting evidence.
- Delivery reported but not independently verified.
- In transit.
- Delayed.
- Delivery information unavailable.

## 8. SLA Performance Assessment

Cargo AI may compare the committed delivery date with the best available shipment evidence.

### 8.1 Potential Delivery Delay

Where a reliable expected delivery date exists:

Potential Delay = Latest Expected Delivery Date − Committed Delivery Date

A positive difference indicates a potential late-delivery exposure.

A zero or negative difference indicates that the current estimate does not show a late delivery relative to the commitment.

This is a planning assessment, not proof of a contractual breach.

### 8.2 Actual Delivery Delay

Where a verified actual delivery date exists:

Actual Delivery Delay = Actual Delivery Date − Committed Delivery Date

The calculation must follow the applicable SLA's definition of delivery completion and its rules for business days, calendar days, delivery windows and exceptions.

### 8.3 Missing Information

If the required dates or delivery evidence are missing, Cargo AI must report that the delay cannot be calculated reliably.

It must not treat an unknown value as zero.

## 9. Penalty Clause Validation

Before estimating potential penalty exposure, Cargo AI must retrieve and validate the applicable penalty clause.

Relevant information may include:

- SLA ID.
- Contract version.
- Penalty rate.
- Penalty calculation basis.
- Currency.
- Grace period.
- Maximum penalty limit.
- Applicable order value or quantity.
- Exclusions.
- Delay-day definition.
- Exception conditions.
- Approval or dispute requirements.

### 9.1 Penalty Rate

The system must verify that the recorded penalty rate belongs to the correct customer and applicable SLA.

A penalty value in an order dataset must not automatically be assumed to be the complete contractual penalty rule.

### 9.2 Penalty Calculation Basis

Possible calculation bases may include:

- Per calendar day of delay.
- Per business day of delay.
- Per shipment.
- Per order.
- Per unit.
- Percentage of order value.
- A fixed amount.
- A capped amount.

Cargo AI must use only the calculation basis established by the applicable terms.

If the basis is missing, conflicting or unclear, the system must not calculate a definitive penalty.

## 10. Potential Penalty Exposure Calculation

A potential penalty estimate may be calculated only when all required contractual terms and supporting data are available.

### 10.1 Simple Daily Penalty Example

Where the verified SLA explicitly specifies a fixed penalty per applicable delay day:

Potential Penalty = Applicable Delay Days × Verified Penalty Rate per Day

This formula is valid only if:

- The daily penalty basis is confirmed.
- The correct SLA version applies.
- The applicable delay-day count is established.
- The relevant grace period is accounted for.
- Any cap or exclusion is applied.
- The order is within the scope of the clause.

### 10.2 Example

Consider a hypothetical order with:

- Verified delay: 3 applicable penalty days.
- Verified penalty rate: ₹5,000 per day.
- No applicable grace period.
- No additional cap or exclusion.

Illustrative potential penalty:

3 × ₹5,000 = ₹15,000

This example demonstrates a calculation method only. It does not represent an actual Cargo AI customer contract.

### 10.3 Capped Penalty

If an applicable contract specifies a maximum penalty:

Potential Penalty = Lesser of Calculated Penalty and Contractual Maximum

This calculation must follow the exact contractual definition.

### 10.4 Percentage-Based Penalty

If the agreement specifies a percentage of order value, the system must verify:

- Applicable order value.
- Percentage rate.
- Calculation basis.
- Applicable delay conditions.
- Maximum limit, if any.

The system must not substitute a daily-rate formula for a percentage-based clause.

## 11. Penalty Exposure Limitations

Potential penalty exposure must not be presented as a confirmed payable amount.

The following may affect the final amount:

- Contractual grace periods.
- Approved extensions.
- Force majeure provisions.
- Customer-caused delays.
- Exclusions.
- Partial deliveries.
- Disputed delivery evidence.
- Penalty caps.
- Contract amendments.
- Customer acceptance conditions.
- Applicable commercial interpretations.

Cargo AI may identify these as factors requiring verification.

Final contractual interpretation and penalty acceptance belong to authorised commercial, finance and legal personnel.

## 12. Partial Delivery and Order Fulfilment

A shipment may contain products associated with one or more customer orders.

Where partial delivery is being considered, Cargo AI should evaluate:

- Total ordered quantity.
- Quantity already delivered.
- Remaining quantity.
- Quantity available for partial fulfilment.
- Customer acceptance requirements.
- Delivery commitment.
- Applicable SLA terms.
- Additional transportation cost.

### 12.1 Partial Fulfilment Assessment

A partial shipment may reduce customer impact, but it may not eliminate the contractual delivery obligation for the remaining quantity.

The system must verify whether the applicable SLA permits partial delivery and how it affects delivery completion.

### 12.2 Quantity Validation

Cargo AI must not assume that an order is fully fulfilled simply because part of its quantity has been delivered.

It should preserve ordered, delivered and outstanding quantities separately wherever reliable data is available.

## 13. Service and Cost Conflict Assessment

A conflict may arise when the lowest-cost transportation option increases the risk of missing a customer commitment.

Alternatively, a faster transportation option may reduce service risk but create substantial additional expense.

Cargo AI should compare the options using consistent evidence.

### 13.1 Service Factors

- Committed delivery date.
- Latest ETA.
- Customer priority.
- Order quantity.
- Potential SLA exposure.
- Production or customer impact.
- Partial-delivery feasibility.

### 13.2 Cost Factors

- Existing freight cost.
- Proposed expedite cost.
- Incremental transportation cost.
- Additional handling charges.
- Available budget.
- Other verified financial exposure.

### 13.3 Decision Comparison

| Option | Service impact | Cost impact |
|---|---|---|
| Retain existing route | Potential delay remains | Avoids additional expedite cost |
| Expedite full order | May improve delivery timing | Higher incremental cost |
| Expedite partial quantity | May protect urgent quantity | Additional cost and coordination |
| Alternative route | Depends on verified route feasibility | May introduce additional charges |
| Inventory transfer | May reduce delivery exposure | Transfer and handling cost |
| Alternative sourcing | Depends on supplier lead time | Additional procurement cost |

These are options for evaluation, not automatically feasible actions.

### 13.4 Escalation

If a service commitment conflicts with financial or operational constraints, Cargo AI must present the trade-offs to authorised management.

It must not independently decide to breach an SLA or approve additional expenditure.

## 14. Customer Priority and Risk Assessment

Cargo AI may use the recorded customer order priority as one input to risk assessment.

Other factors include:

- Potential delay.
- Production dependency.
- Customer importance as established by authorised records.
- Quantity affected.
- Stock-out exposure.
- Penalty exposure.
- Available mitigation options.

A Critical or High priority label must be interpreted using the relevant organisational policy.

The system must not invent additional priority rules.

## 15. Customer Communication and Escalation

Customer communication may be necessary when delivery commitments are at risk.

Cargo AI may prepare an internal summary or draft communication containing:

- Order reference.
- Current shipment status.
- Expected delivery information.
- Potential impact.
- Available mitigation options.
- Unresolved uncertainties.

However, customer communication and revised delivery commitments must be reviewed and approved by authorised customer-service or commercial personnel.

Cargo AI must not independently:

- Notify customers of unapproved commitments.
- Change delivery promises.
- Accept or reject penalty claims.
- Negotiate contract terms.
- Admit contractual liability.
- Promise compensation.

## 16. SLA Investigation Workflow

Cargo AI should follow this process.

**Step 1 – Identify the customer order**

Retrieve customer ID, order ID, SKU, quantity and shipment reference.

**Step 2 – Validate the relationship**

Confirm customer, order, product and shipment consistency.

**Step 3 – Retrieve the applicable SLA**

Identify the SLA ID, version, effective date and contractual applicability.

**Step 4 – Verify the delivery commitment**

Confirm the committed delivery date and timezone.

**Step 5 – Retrieve shipment evidence**

Review current status, tracking events, latest ETA and actual delivery evidence, if available.

**Step 6 – Identify potential service exposure**

Compare the delivery commitment with the available shipment evidence.

**Step 7 – Validate the penalty clause**

Confirm the penalty rate, calculation basis, applicable days, grace period and cap.

**Step 8 – Calculate potential exposure**

Calculate only when all required terms and data are available.

**Step 9 – Review partial fulfilment**

Assess whether partial delivery is permitted and operationally feasible.

**Step 10 – Compare mitigation options**

Evaluate expediting, rerouting, inventory transfer and other supported alternatives.

**Step 11 – Assess cost and budget**

Calculate incremental cost and verify available budget.

**Step 12 – Prepare an evidence-based report**

Present service impact, potential penalty exposure, cost implications and uncertainties.

**Step 13 – Escalate conflicts**

Refer service-versus-cost conflicts to authorised management.

**Step 14 – Record decisions**

Preserve approval status, authorised changes and subsequent investigation outcomes.

## 17. Example Investigation

Consider a hypothetical customer order associated with a delayed shipment.

The latest ETA indicates that the order may arrive after the committed delivery date.

Cargo AI should:

1. Retrieve the customer and order details.
2. Verify the associated shipment and SKU.
3. Retrieve the applicable SLA.
4. Confirm the correct SLA version.
5. Verify the committed delivery date.
6. Review the latest tracking events.
7. Identify the latest ETA and its reliability.
8. Retrieve the applicable penalty clause.
9. Verify the penalty calculation basis.
10. Estimate potential exposure only if the necessary terms and data exist.
11. Compare the cost of expediting with the potential service impact.
12. Check available budget and operational capacity.
13. Identify whether partial fulfilment is permitted.
14. Present the alternatives and assumptions.
15. Escalate any service-versus-cost conflict to authorised management.

If the penalty calculation basis cannot be verified, Cargo AI should report that potential penalty exposure cannot be reliably quantified.

It must not invent a contractual amount.

## 18. Relevant Cargo AI Data Sources

| Dataset | Application |
|---|---|
| Customer Orders & SLA | Customer, order, SKU, priority, commitment, SLA ID and recorded penalty rate |
| Shipment Master | Shipment status, route, carrier and actual arrival information |
| Tracking Events | Shipment movement and delivery observations |
| Carrier Records | Carrier capability and transportation information |
| Lane/Port Records | Route reference information |
| Inventory Records | Stock availability and fulfilment alternatives |
| Purchase Orders | Incoming replenishment |
| Freight Rate Records | Transportation cost comparison |
| Logistics Budgets | Available budget and committed expenditure |
| Knowledge Base Index | Customer and approval policy references |

The current synthetic customer-order dataset does not contain every possible contractual term, such as complete SLA version history, grace periods, penalty caps, exclusions or actual delivery proof for every order.

Cargo AI must identify these missing fields rather than assume that the recorded daily penalty rate represents the complete contractual calculation.

## 19. Agent Responsibilities and Restrictions

### Shipment Investigation Agent

May:

- Retrieve shipment and tracking evidence.
- Investigate delivery delays.
- Compare shipment ETA with customer commitments.
- Identify missing or conflicting delivery information.

### Risk Assessment Agent

May:

- Assess potential SLA exposure.
- Prioritise at-risk customer orders.
- Evaluate production, inventory and customer impact.
- Identify unresolved contractual information.

### Inventory & Sourcing Agent

May:

- Identify available stock.
- Evaluate alternative sourcing.
- Assess inventory transfers and replenishment possibilities.

### Mitigation Planning Agent

May:

- Compare expedite and rerouting costs.
- Assess service-versus-cost trade-offs.
- Calculate supported financial estimates.
- Prepare mitigation recommendations for review.

### Prohibited Actions

No agent may:

- Apply an unverified SLA version.
- Invent committed delivery dates.
- Invent penalty terms.
- Present potential exposure as a confirmed payable amount.
- Accept or reject penalty claims.
- Negotiate customer contracts.
- Change delivery commitments without authorisation.
- Promise compensation.
- Approve additional expenditure.
- Send unapproved customer communications.

## 20. Escalation Conditions

Escalation is required when:

- The applicable SLA version cannot be established.
- Customer, order, product or shipment records conflict.
- The committed delivery date is missing or disputed.
- Shipment delivery evidence is unavailable.
- The penalty calculation basis is unclear.
- Grace periods or penalty caps are unknown.
- Potential service exposure is significant.
- Full-order delivery is at risk.
- Partial delivery requires customer approval.
- Expedite costs exceed available budget.
- Service commitments conflict with cost controls.
- Contractual interpretation or customer negotiation is required.

The escalation should include the customer, order, SKU, shipment, applicable SLA reference, committed delivery date, latest ETA, potential delay, verified penalty terms, estimated exposure, mitigation options and unresolved questions.

## 21. Key Decision Principles

1. Match the customer, order, product and applicable SLA version.
2. Confirm the committed delivery date and penalty calculation basis.
3. Validate shipment status and actual delivery evidence.
4. Quantify potential exposure only when the required terms and data exist.
5. Distinguish potential SLA exposure from a confirmed contractual penalty.
6. Preserve missing information and conflicting evidence.
7. Compare service benefits with incremental mitigation costs.
8. Check partial-delivery feasibility and contractual conditions.
9. Escalate conflicts between service commitments and cost controls.
10. Leave contractual decisions and customer commitments with authorised personnel.

## 22. Document Limitations

This document provides synthetic classroom guidance for customer SLA assessment and penalty exposure analysis.

It does not establish actual customer agreements, legal interpretations, contractual penalty obligations, grace periods or financial approval authority.

Actual SLA terms must be retrieved from authoritative and applicable contractual records. Final contractual and commercial decisions must be made by authorised personnel.

**End of Document – Customer SLA and Penalty Policy**