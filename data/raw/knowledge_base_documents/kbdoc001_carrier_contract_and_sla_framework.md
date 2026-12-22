# Carrier Contract and SLA Framework

**Document ID:** KBDOC001  
**Version:** 1.0  
**Document Type:** Carrier Contracts  
**Source:** Synthetic Classroom Material  
**Project:** Cargo AI – Agentic Supply Chain Risk Intelligence and Decision Support System

---

## 1. Purpose

This document establishes a structured framework for reviewing carrier contracts, service-level agreements (SLAs), transportation commitments and carrier performance.

Its purpose is to help Cargo AI investigate shipment delays, identify potential service-level deviations, compare carrier performance and provide evidence-based recommendations.

The framework supports carrier evaluation across sea, road and air transportation.

**Important:** This is synthetic classroom guidance, not a real commercial contract, legally binding agreement or authorised carrier instruction. Actual contractual terms must be obtained from verified and approved documents.

## 2. Scope

This framework applies to:

- Carrier identification and qualification.
- Contract and SLA applicability checks.
- Transit-time commitment verification.
- Carrier performance analysis.
- Delay and service deviation investigation.
- Freight service comparison.
- Contractual exception identification.
- Escalation of disputed or unclear contractual terms.

The framework is relevant to all three Cargo AI operational hubs:

- **Hub W – Mumbai Gateway:** Imported electronic components and machinery parts.
- **Hub S – Chennai:** Automotive parts, export consignments and domestic road transportation.
- **Hub N – Delhi NCR:** Regional distribution, consumer goods and temperature-sensitive products.

## 3. Carrier and Contract Identification

Before applying any contract term, the system must establish that the contract actually applies to the shipment being investigated.

The following information should be checked:

| Attribute | Validation requirement |
|---|---|
| Carrier ID | Match the shipment carrier with the carrier master record. |
| Carrier name | Confirm the carrier identity. |
| Transport mode | Verify sea, road or air service applicability. |
| Lane | Confirm the origin and destination route. |
| Service type | Verify whether the contract covers the required service. |
| Contract version | Identify the applicable document version. |
| Effective date | Confirm that the contract was effective on the relevant date. |
| Expiry date | Confirm that the contract had not expired. |
| Cargo category | Check whether the cargo is covered by the agreement. |
| Special conditions | Identify exclusions and additional requirements. |

A carrier's existence in the carrier master dataset does not automatically prove that it is approved for every mode, lane or service.

If carrier capability and shipment mode conflict, the system must flag the mismatch for investigation.

## 4. Contract Version and Validity Verification

Contract versions and validity periods must be checked before extracting service commitments.

The system should:

1. Identify the relevant contract document.
2. Read its version number.
3. Check the effective date.
4. Check the expiry date, if specified.
5. Determine whether the contract applied on the shipment's relevant service date.
6. Identify whether a newer version supersedes the older document.
7. Preserve the source document and its version in the investigation record.

An expired contract must not be treated as current merely because it appears in the knowledge base.

If two documents contain conflicting terms, the system must not arbitrarily select one. It should compare document authority, version, effective dates and applicability, then escalate unresolved conflicts.

Missing or unclear contract validity information must be reported as an evidence gap.

## 5. Service-Level Agreement (SLA) Components

An SLA describes the expected service commitments between a customer, logistics provider or carrier.

When available in an authorised contract, the system may examine the following components.

### 5.1 Transit-Time Commitment

Transit-time commitment represents the agreed or documented duration for transporting cargo between specified locations.

The system should compare:

- Planned departure date.
- Expected arrival date.
- Actual departure and arrival observations.
- Contractual transit-time commitment.
- Historical transit duration.
- Delays at origin, transshipment and destination.

Historical averages can help identify unusual performance, but they must not replace contractual commitments.

### 5.2 Delivery Performance

Delivery performance measures whether shipments meet their documented delivery commitments.

Possible indicators include:

- On-time delivery percentage.
- Average transit duration.
- Average delivery delay.
- Number of delayed shipments.
- Number of incomplete shipment records.
- Frequency of repeated ETA revisions.

A delivery performance calculation may be expressed as:

On-Time Delivery Rate = (On-Time Deliveries / Eligible Completed Deliveries) × 100

Only shipments with reliable completion and commitment data should be included.

Open, in-transit or missing-arrival records must not automatically be classified as failed deliveries.

### 5.3 Shipment Visibility

Shipment visibility refers to the availability and reliability of tracking information.

The system should review:

- Tracking-event frequency.
- Latest observation timestamp.
- Missing tracking intervals.
- Duplicate observations.
- Conflicting shipment statuses.
- Time-zone consistency.
- Tracking source reliability.

A missing tracking update is a visibility concern, but it does not independently prove that the shipment is physically delayed.

### 5.4 Service Exceptions

A contract may define exceptions that affect service commitments.

Examples of possible exception categories include:

- Severe weather.
- Port congestion.
- Customs inspections.
- Government restrictions.
- Road closures.
- Carrier operational disruptions.
- Incorrect shipment documentation.

These are investigation categories, not automatically accepted contractual exemptions.

The actual contract must establish whether an exception is recognised and what evidence is required.

## 6. Carrier Performance Investigation

Cargo AI should analyse carrier performance using both structured records and supporting operational evidence.

The investigation should consider:

### 6.1 Historical Performance

Use shipment and tracking history to examine:

- Total shipments handled.
- Completed shipments.
- Delayed shipments.
- Average transit duration.
- Repeated ETA revisions.
- Tracking-data completeness.
- Mode-specific performance.

Comparisons should use appropriate groups, such as the same carrier, transportation mode and lane.

A carrier handling mostly long-distance sea shipments should not be directly compared with a carrier handling short-distance road shipments without considering the differences.

### 6.2 Lane-Specific Performance

Carrier performance may vary across different transportation lanes.

The system should examine:

- Origin and destination.
- Transshipment locations.
- Port or terminal dwell.
- Historical delays.
- Weather disruptions.
- Road restrictions.
- Route-specific capacity constraints.

A carrier may perform well on one lane but poorly on another.

Therefore, carrier-level averages should not be treated as sufficient evidence for every shipment.

### 6.3 Carrier Capability Verification

The carrier master dataset should be checked to confirm supported transportation modes.

For example, if a shipment uses sea freight but its assigned carrier record only lists air transportation, the system should flag a carrier capability mismatch.

The system must not silently correct the carrier assignment or assume that the carrier can perform the service.

## 7. Contractual Cost and Penalty Analysis

Where verified contract terms are available, Cargo AI may support financial exposure analysis.

Potential cost categories include:

- Freight charges.
- Expedite surcharges.
- Demurrage.
- Detention.
- Documented service penalties.
- Additional handling charges.
- Other explicitly documented contractual charges.

The system should distinguish between:

1. Actual expenditure.
2. Committed expenditure.
3. Estimated additional cost.
4. Potential contractual penalty.
5. Unverified financial exposure.

A potential penalty must only be calculated when the applicable customer or carrier agreement provides the necessary calculation basis.

For example, a daily penalty calculation may be:

Potential Penalty = Eligible Delay Days × Verified Penalty Rate

However, the system must first verify the contractual trigger, eligible delay period, grace period, exclusions and applicable rate.

It must not assume that every delayed shipment automatically attracts a penalty.

## 8. Carrier and SLA Investigation Workflow

When a user asks why a shipment is delayed or whether a carrier has violated its service commitment, Cargo AI should follow this process:

**Step 1 – Identify the shipment**

Retrieve the shipment ID, assigned carrier, mode, lane, origin, destination and planned delivery commitment.

**Step 2 – Verify carrier capability**

Check whether the carrier supports the shipment's transportation mode and relevant service.

**Step 3 – Verify contract applicability**

Identify the correct contract, version, validity period, service type and applicable lane.

**Step 4 – Retrieve tracking evidence**

Examine shipment milestones, latest tracking observations, ETA revisions and actual arrival information.

**Step 5 – Investigate possible causes**

Correlate carrier information with port congestion, weather, customs events and lane disruptions.

**Step 6 – Compare SLA performance**

Compare documented commitments with verified shipment observations.

**Step 7 – Estimate business impact**

Identify affected customer orders, committed delivery dates, inventory exposure and potential service consequences.

**Step 8 – Prepare findings**

Separate confirmed facts, possible causes, unresolved conflicts and missing evidence.

**Step 9 – Recommend escalation**

Refer disputed contractual interpretations, potential claims or service disputes to authorised personnel.

## 9. Example Investigation

Consider a hypothetical shipment assigned to a sea-freight carrier.

The shipment's expected arrival date has been revised several times, and its latest tracking update indicates that it remains in transit.

Cargo AI should:

1. Retrieve the shipment and carrier records.
2. Confirm that the carrier supports sea transportation.
3. Verify the applicable contract and lane.
4. Compare committed transit time with observed tracking milestones.
5. Examine port congestion and weather records.
6. Identify affected customer orders.
7. Estimate potential delivery and inventory impact.
8. Present possible mitigation options with supporting evidence.

If the contract document does not contain a verified penalty rate, Cargo AI must report that the penalty exposure cannot yet be calculated.

The investigation should not declare a contractual breach solely because the shipment is delayed.

## 10. Data Sources and Evidence Requirements

The following Cargo AI datasets may support this framework:

| Dataset | Usage |
|---|---|
| Shipment Master | Shipment identity, carrier, mode and lane |
| Tracking Events | Shipment milestones and tracking history |
| Carrier Records | Carrier identity and supported modes |
| Lane/Port Records | Route and transportation details |
| Disruption & Weather Events | Potential disruption evidence |
| Customer Orders & SLA | Customer delivery commitments |
| Freight Rate & Cost Records | Transportation cost comparison |
| Knowledge Base Index | Contract and document metadata |

The relevant contract document must also be retrieved from the knowledge base.

Every important finding should retain its source, timestamp and applicable record identifier wherever available.

## 11. Agent Responsibilities and Restrictions

The Shipment Investigation Agent may:

- Retrieve carrier and shipment information.
- Verify carrier capability.
- Identify contract applicability issues.
- Compare tracking history with documented commitments.
- Identify repeated delays.
- Highlight missing or conflicting contract evidence.
- Prepare an evidence-based investigation report.

The Risk Assessment Agent may:

- Evaluate shipment delay exposure.
- Identify customer and inventory impact.
- Prioritise operational risks.
- Highlight possible SLA consequences.

The Mitigation Planning Agent may:

- Compare alternative transportation options.
- Estimate additional freight and delay-related costs.
- Present cost-versus-service trade-offs.

However, no agent may:

- Invent contractual terms or service guarantees.
- Declare a contractual breach without sufficient evidence.
- Create or modify a carrier contract.
- Approve financial claims or penalties.
- Book transportation capacity automatically.
- Change carrier assignments without approval.
- Communicate contractual claims externally without authorisation.

All consequential commercial and operational decisions require human approval.

## 12. Escalation Conditions

Escalation is required when:

- Contract versions conflict.
- Contract validity cannot be established.
- Carrier mode capability does not match the shipment.
- Service commitments are unclear.
- Potential contractual penalties are disputed.
- Tracking evidence conflicts with shipment records.
- A shipment has significant customer or production impact.
- A contractual exception requires interpretation.

The escalation record should include:

- Shipment ID.
- Carrier ID.
- Contract document and version.
- Relevant SLA commitment.
- Supporting evidence.
- Identified issue.
- Potential business impact.
- Recommended next action.
- Responsible reviewer.
- Approval status and timestamp.

## 13. Key Decision Principles

1. Contract applicability must be verified before using contractual terms.
2. Historical carrier performance does not replace contractual commitments.
3. A delay is not automatically a contractual breach.
4. Missing tracking information must be treated as uncertainty, not proof of a physical delay.
5. Carrier capability must be checked against transportation mode and service.
6. Potential penalties must be supported by verified contractual terms.
7. Conflicting or outdated documents must be escalated.
8. Every recommendation must retain its evidence and assumptions.
9. Human approval is required for consequential commercial decisions.

## 14. Document Limitations

This document provides a generic framework for synthetic Cargo AI classroom scenarios.

It does not establish actual carrier agreements, legally enforceable SLAs, guaranteed transit durations, penalty rates, service-level thresholds or commercial approval limits.

Such information must be obtained from authorised operational and contractual sources before being used for real business decisions.

**End of Document – Carrier Contract and SLA Framework**