# Customs Documentation Procedure

**Document ID:** KBDOC007  
**Version:** 1.0  
**Document Type:** Customs Procedure  
**Source:** Synthetic Classroom Material  
**Project:** Cargo AI – Agentic Supply Chain Disruption and Shipment Risk Intelligence System

---

## 1. Purpose

This document establishes a structured procedure for investigating customs documentation issues and identifying their potential impact on international shipments.

It guides Cargo AI in checking shipment identity, reviewing applicable document requirements, recording customs clearance stages, identifying stated hold reasons and assessing the operational consequences of unresolved customs issues.

The objective is to provide accurate customs-status visibility and support timely escalation to authorised compliance personnel.

This document is synthetic classroom guidance. Actual customs requirements, documentation obligations and clearance decisions must be verified by authorised customs and compliance personnel.

## 2. Scope

This procedure applies to:

- Import shipments.
- Export shipments.
- Customs documentation checks.
- Pending customs clearance.
- Documentation queries.
- Invoice verification.
- Certificate-related holds.
- Product classification reviews.
- Customs system delays.
- Customs status inconsistencies.
- Shipment delays caused by unresolved documentation requirements.

It supports international and cross-border shipment investigations involving Cargo AI's three operational hubs:

- **Hub W – Mumbai Gateway:** Imported electronic components and machinery parts.
- **Hub S – Chennai:** Automotive components and export consignments.
- **Hub N – Delhi NCR:** Regional distribution and consumer goods.

The applicable customs requirements depend on the shipment, country, product, transaction and relevant regulatory framework.

This guide does not establish the actual legal requirements for any particular shipment.

## 3. Customs Documentation Overview

Customs documentation supports the identification, valuation, classification and regulatory assessment of goods moving across applicable borders.

Depending on the shipment and jurisdiction, relevant records may include:

- Commercial invoice.
- Packing list.
- Bill of lading.
- Air waybill.
- Certificate of origin.
- Import or export declarations.
- Product-specific certificates.
- Applicable permits or licences.
- Other supporting documents required by the authorised compliance team.

Not every document applies to every shipment.

Cargo AI must use an authorised and shipment-specific document checklist rather than assuming that all listed documents are mandatory.

## 4. Shipment Identity Validation

Before investigating a customs issue, Cargo AI must verify the shipment identity.

The system should retrieve:

- Shipment ID.
- Shipment origin.
- Shipment destination.
- Transport mode.
- Carrier ID.
- Lane ID.
- Associated purchase orders, where applicable.
- Associated customer orders, where applicable.
- SKU and product category.
- Relevant customs record.

The shipment reference in the customs record must match the shipment being investigated.

If the shipment reference is missing, invalid or inconsistent, the system must flag the data-quality issue.

It must not associate a customs hold with another shipment based on an approximate or partial match.

## 5. Applicable Document Checklist

The authorised compliance team should provide or validate the applicable document checklist.

Cargo AI may use this checklist to identify whether required documentation has been recorded.

Potential document categories include:

| Document category | General purpose |
|---|---|
| Commercial invoice | Records transaction and commercial information |
| Packing list | Describes package contents and quantities |
| Bill of lading | Sea-freight transportation document |
| Air waybill | Air-freight transportation document |
| Certificate of origin | Supports origin-related information |
| Product certificate | Supports applicable product-specific requirements |
| Import/export declaration | Records applicable customs declaration information |
| Permit or licence | Supports regulated or restricted activities, where applicable |

The list is illustrative, not a universal customs checklist.

Cargo AI must not determine legal document applicability independently.

### 5.1 Document Completeness

For each applicable document, the system may record:

- Document name.
- Document reference.
- Shipment ID.
- Document version.
- Submission status.
- Verification status.
- Issue date.
- Expiry date, where applicable.
- Source.
- Last updated timestamp.
- Responsible team.

The system should distinguish between:

- Available.
- Missing.
- Submitted.
- Under review.
- Verified by authorised personnel.
- Rejected or queried.
- Expired.
- Unknown.

A document being available in a repository does not automatically mean that it has been accepted by customs authorities.

## 6. Customs Clearance Stage

Cargo AI should record the shipment's current customs clearance stage using the available customs records.

Possible stages include:

- Documentation Review.
- Under Customs Review.
- Pending Clearance.
- Cleared.
- Completed.
- Other explicitly recorded stages.

The system must preserve the original recorded status and clearance-stage values.

It must not assume that a shipment is customs-cleared merely because a tracking event indicates arrival at a destination port or airport.

### 6.1 Status Interpretation

Cargo AI should distinguish between:

**Customs record status:** The recorded status of the customs-related case or process.

**Clearance stage:** The recorded stage of the customs review or clearance activity.

**Shipment status:** The overall transportation status recorded in the shipment master.

These fields may represent different operational processes and must not be treated as interchangeable.

If the values appear inconsistent, the system should report the discrepancy and request verification.

## 7. Hold Reason Investigation

When a customs record contains a hold reason, Cargo AI should preserve and report the exact recorded reason.

Examples include:

- Invoice verification.
- Certificate pending.
- Classification review.
- Other explicitly documented reasons.

For each hold, record:

- Shipment ID.
- Customs record ID.
- Stated hold reason.
- Clearance stage.
- Current status.
- Record timestamp.
- Available supporting documents.
- Source of the information.
- Last update timestamp.

The agent may explain the operational meaning of a recorded hold reason at a general level.

It must not make a legal determination about the sufficiency of documents or independently decide whether a hold should be removed.

## 8. Documentation Issue Investigation

Cargo AI should investigate customs-related issues systematically.

### 8.1 Invoice Verification

Where the recorded hold reason is invoice verification, the system may identify whether an invoice is available and whether the customs record indicates an unresolved review.

It must not independently certify the commercial value, tax treatment or legal correctness of the invoice.

### 8.2 Certificate Pending

Where a certificate is recorded as pending, the system may identify the missing or unresolved certificate reference.

The authorised compliance team must determine the applicable certificate requirement and required corrective action.

### 8.3 Classification Review

Where classification review is recorded, Cargo AI may flag the issue and identify the associated shipment and product information.

It must not independently assign or approve a legally binding customs classification.

### 8.4 Other or Unspecified Holds

If a hold reason is missing, ambiguous or not covered by the available records, the system should preserve the recorded value and escalate the issue.

It must not invent a reason for the customs hold.

## 9. Customs Evidence and Source Validation

Customs-related information must be evaluated for accuracy, completeness and applicability.

Cargo AI should consider:

- Source authority.
- Shipment identity.
- Document reference.
- Record timestamp.
- Last updated timestamp.
- Document version.
- Validity period.
- Country and jurisdiction.
- Product applicability.
- Import or export applicability.
- Consistency with other available records.

### 9.1 Conflicting Records

If a customs record indicates Pending while another source indicates Cleared, Cargo AI must:

1. Preserve both observations.
2. Identify their sources.
3. Compare timestamps.
4. Check whether they refer to the same shipment and clearance process.
5. Identify whether one record is stale.
6. Avoid declaring clearance complete without authoritative confirmation.
7. Escalate unresolved discrepancies.

### 9.2 Missing Information

Examples include:

- Missing customs record.
- Missing document reference.
- Unknown clearance stage.
- Missing hold reason.
- Unavailable document checklist.
- Expired supporting document.
- Unverified clearance confirmation.

The system must clearly distinguish missing information from a confirmed customs violation or rejection.

## 10. Customs Delay and Shipment Impact

A customs hold may affect the shipment's transportation schedule and downstream operations.

Cargo AI should evaluate the following.

### 10.1 Shipment Impact

Check:

- Current shipment status.
- Customs clearance stage.
- Latest tracking observation.
- Port or airport location.
- Time spent awaiting clearance, where timestamps permit.
- Expected next transportation stage.

### 10.2 Customer Impact

Identify:

- Associated customer orders.
- Customer priority.
- Committed delivery date.
- Quantity affected.
- Potential SLA exposure.
- Possible delivery-window impact.

### 10.3 Inventory and Production Impact

Review:

- Available inventory at the destination hub.
- Reserved quantity.
- Incoming purchase orders.
- Replenishment requirements.
- Production dependency.
- Potential stock-out exposure.

Available Inventory = On-hand Quantity − Reserved Quantity

Where reliable demand information is available:

Stock Cover (Days) = Available Inventory / Average Daily Demand

If daily demand is unavailable, stock cover must not be invented.

### 10.4 Financial Impact

Potential financial exposure may include:

- Demurrage.
- Detention.
- Storage.
- Additional handling.
- Delayed delivery costs.
- Verified contractual penalties.
- Additional transportation expenses.

All financial calculations must use applicable documented terms and reliable dates.

A potential customs delay must not automatically be treated as a confirmed financial penalty.

## 11. Customs-Related Mitigation Assessment

Cargo AI may identify possible operational mitigation options while the customs issue is being resolved.

Possible options include:

- Follow up with the authorised compliance team.
- Obtain missing information through the approved documentation process.
- Review alternative inventory availability.
- Evaluate approved sourcing options.
- Assess available stock at another hub.
- Replan downstream transportation after clearance.
- Notify authorised internal stakeholders through approved channels.

The system must not recommend bypassing customs controls.

Changing the transportation route does not automatically resolve an outstanding customs hold.

Air freight or alternative transportation should not be presented as a solution to an unresolved regulatory or documentation requirement unless the authorised compliance team confirms that the proposed movement is permissible.

## 12. Customs Investigation Workflow

Cargo AI should follow this procedure.

**Step 1 – Identify the shipment**

Retrieve shipment ID, origin, destination, mode, carrier and lane.

**Step 2 – Retrieve customs records**

Identify the corresponding customs record and validate the shipment reference.

**Step 3 – Check the applicable document checklist**

Use a checklist validated by authorised compliance personnel.

**Step 4 – Record document status**

Identify available, missing, submitted, verified, queried or unknown documentation.

**Step 5 – Record clearance stage**

Preserve the recorded customs status and clearance stage.

**Step 6 – Identify the stated hold reason**

Record the exact hold reason without inventing an explanation.

**Step 7 – Validate evidence**

Check source authority, timestamps, document applicability and consistency.

**Step 8 – Investigate shipment movement**

Review tracking events and identify whether the customs issue may affect the transportation timeline.

**Step 9 – Assess business impact**

Identify affected orders, inventory requirements, production exposure and possible additional costs.

**Step 10 – Evaluate operational alternatives**

Check inventory, approved sourcing and other permissible mitigation options.

**Step 11 – Prepare an investigation report**

Document confirmed information, missing evidence, unresolved issues and operational consequences.

**Step 12 – Escalate to compliance**

Submit unresolved customs matters to the authorised compliance team.

## 13. Example Investigation

Consider a hypothetical imported shipment of electronic components intended for Hub W.

The customs record indicates:

- Shipment status: Under Review.
- Clearance stage: Documentation Review.
- Hold reason: Invoice verification.

Cargo AI should:

1. Retrieve the shipment and verify its identity.
2. Retrieve the corresponding customs record.
3. Check the applicable document checklist.
4. Identify whether the invoice reference is available.
5. Record the exact customs status and hold reason.
6. Check the latest tracking observation.
7. Identify the current shipment location, where supported by evidence.
8. Review the affected customer orders.
9. Check available inventory at Hub W.
10. Assess possible production and delivery impact.
11. Identify any potential storage or other logistics costs using verified terms.
12. Prepare an escalation report for authorised compliance personnel.

Cargo AI must not decide that the invoice is legally sufficient or submit a customs filing.

The customs issue remains unresolved until the authorised personnel or authoritative source confirms the relevant outcome.

## 14. Relevant Cargo AI Data Sources

| Dataset | Application |
|---|---|
| Shipment Master | Shipment identity, origin, destination and carrier |
| Tracking Events | Shipment movement and port or airport observations |
| Carrier Records | Carrier identity and transportation capability |
| Lane/Port Records | Route and port reference information |
| Disruption & Weather Events | Relevant transportation disruptions |
| Customer Orders & SLA | Customer commitments and delivery impact |
| Purchase Orders | Incoming replenishment information |
| SKU Master | Product identity and category |
| Inventory Records | Stock availability and production exposure |
| Customs Compliance Records | Customs status, clearance stage and hold reason |
| Freight Rate & Cost Records | Transportation cost assessment |
| Logistics Budgets | Available budget and expenditure |
| Knowledge Base Index | Relevant operational and compliance guidance |

The customs compliance dataset provides recorded shipment-related information. It does not establish the complete legal document requirements for every jurisdiction or transaction.

## 15. Agent Responsibilities and Restrictions

### Shipment Investigation Agent

May:

- Retrieve customs records.
- Match customs references to shipment IDs.
- Examine tracking information.
- Identify shipment-status inconsistencies.
- Record customs-related delay evidence.

### Risk Assessment Agent

May:

- Evaluate delivery and customer impact.
- Identify inventory and production exposure.
- Prioritise unresolved customs-related shipment risks.
- Highlight potential financial exposure.

### Inventory & Sourcing Agent

May:

- Check available inventory.
- Review incoming purchase orders.
- Evaluate approved sourcing alternatives.
- Assess inventory transfer possibilities.

### Mitigation Planning Agent

May:

- Compare permissible operational alternatives.
- Evaluate downstream transportation options.
- Estimate logistics cost implications.
- Prepare escalation and mitigation recommendations.

### Prohibited Actions

No agent may:

- Submit customs declarations or filings.
- Approve customs clearance.
- Release goods from customs holds.
- Interpret this document as legal advice.
- Independently determine legally binding product classifications.
- Certify invoice or certificate correctness.
- Bypass customs requirements.
- Recommend unverified documentation as compliant.
- Make external regulatory representations.
- Commit operational or commercial changes without authorisation.

## 16. Escalation Conditions

Escalation to authorised compliance personnel is required when:

- A customs hold remains unresolved.
- Required documentation is missing.
- Invoice verification is pending.
- A certificate is recorded as pending.
- Product classification review remains open.
- Customs status is contradictory.
- Document validity or applicability is uncertain.
- A shipment is held at a port or airport.
- A customs issue threatens a critical delivery.
- Additional financial exposure may arise.
- The applicable legal requirement cannot be verified.

The escalation record should include:

- Shipment ID.
- Customs record ID.
- Origin and destination.
- Carrier and transportation mode.
- Current customs status.
- Clearance stage.
- Stated hold reason.
- Applicable document checklist reference.
- Document availability and verification status.
- Supporting evidence.
- Source and timestamp.
- Affected customer orders.
- Inventory and production impact.
- Potential financial exposure.
- Unresolved questions.
- Required compliance decision.

## 17. Key Decision Principles

1. Check shipment identity and the applicable document checklist.
2. Record document status, clearance stage and stated hold reason.
3. Preserve source references and timestamps.
4. Distinguish customs status from shipment transportation status.
5. Do not assume that a document is accepted merely because it is available.
6. Separate missing information from confirmed compliance violations.
7. Assess customer, inventory and operational impact.
8. Do not recommend bypassing customs requirements.
9. Do not submit customs filings or interpret this guide as legal advice.
10. Escalate unresolved holds to the authorised compliance team.
11. Require authoritative confirmation before treating a customs hold as cleared.

## 18. Document Limitations

This document provides synthetic classroom guidance for customs documentation investigation and operational decision support.

It does not establish actual customs laws, country-specific documentation requirements, legally binding product classifications, tax obligations, import/export permissions or official clearance decisions.

All actual customs requirements and regulatory decisions must be verified by authorised customs and compliance personnel.

**End of Document – Customs Documentation Procedure**