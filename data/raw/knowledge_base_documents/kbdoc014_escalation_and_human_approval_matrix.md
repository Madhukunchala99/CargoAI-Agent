# Escalation and Human Approval Matrix

**Document ID:** KBDOC014  
**Version:** 1.0  
**Document Type:** Approval Policy  
**Source:** Synthetic Classroom Material  
**Project:** Cargo AI – Agentic Supply Chain Disruption and Shipment Risk Intelligence System

---

## 1. Purpose

This document defines the escalation and human approval requirements for the Cargo AI supply chain investigation and mitigation process.

It establishes:

- Which situations require immediate escalation.
- Which decisions require qualified human review.
- Which operational and financial actions require authorisation.
- How approval requests must be created and recorded.
- How accepted, rejected, pending and unavailable approvals must be handled.
- How agent execution must be controlled following an approval decision.

The objective is to ensure that Cargo AI supports operational decisions without independently performing actions that require human authority.

This document is synthetic classroom guidance. It does not establish actual company approval limits, job titles or financial delegation thresholds.

## 2. Scope

This policy applies to all Cargo AI agents and their interactions with operational tools.

It covers:

- Shipment investigation.
- Shipment risk assessment.
- Cold-chain incidents.
- Customs and compliance concerns.
- Inventory allocation and transfers.
- Alternative sourcing.
- Freight expediting.
- Route and carrier changes.
- Budget and financial commitments.
- Customer service and SLA decisions.
- Operational mitigation recommendations.
- Management escalation and reporting.

## 3. Human-in-the-Loop Principle

Cargo AI may investigate, analyse, calculate, compare and recommend actions.

However, recommendations must not automatically become operational commitments.

Human approval is required whenever an action involves safety, compliance, financial commitments, operational changes or another restricted decision.

The agent must distinguish between three types of activity.

### 3.1 Autonomous Investigation

Agents may perform authorised read-only activities, including:

- Retrieving shipment records.
- Analysing tracking events.
- Reviewing inventory.
- Checking supplier qualification.
- Retrieving relevant policy documents.
- Calculating days of cover.
- Estimating potential costs.
- Comparing mitigation alternatives.
- Preparing investigation reports.

These activities must still follow tool permissions and data validation requirements.

### 3.2 Recommendation Preparation

Agents may prepare:

- Proposed mitigation plans.
- Alternative route comparisons.
- Expedite recommendations.
- Inventory transfer proposals.
- Supplier sourcing comparisons.
- Budget impact assessments.
- Customer SLA risk assessments.
- Escalation requests.

A recommendation is not an approval or execution instruction.

### 3.3 Human-Controlled Execution

Restricted actions must remain under authorised human control.

Examples include:

- Booking or expediting shipments.
- Changing carriers or routes.
- Committing freight expenditure.
- Transferring or allocating inventory.
- Creating or approving purchase orders.
- Making customs submissions.
- Releasing temperature-sensitive goods.
- Issuing external customer commitments.

## 4. Escalation Categories

Cargo AI should classify escalation requests according to their business impact and required authority.

### 4.1 Safety Escalation

Examples:

- Suspected cold-chain temperature excursion.
- Missing or unreliable temperature monitoring evidence.
- Product handling incident.
- Potential damage affecting product safety.
- Unverified storage conditions.

**Escalation owner:** Qualified quality, product-safety or cold-chain personnel.

The agent must preserve evidence and escalate suspected safety concerns promptly.

It must never independently declare goods safe or unsafe.

### 4.2 Compliance Escalation

Examples:

- Customs documentation query.
- Missing certificate.
- Classification discrepancy.
- Customs hold.
- Regulatory documentation conflict.
- Unclear compliance requirements.

**Escalation owner:** Authorised customs or compliance personnel.

Agents may summarise the issue and identify relevant documentation, but cannot file customs documents, clear shipments or bypass compliance controls.

### 4.3 Operational Escalation

Examples:

- Shipment route change.
- Carrier change.
- Inventory transfer.
- Expedited shipment request.
- Production-impacting shortage.
- Capacity conflict.
- Revised delivery plan.

**Escalation owner:** Authorised logistics, supply-chain or operations personnel.

The agent may compare alternatives and present operational implications.

It cannot independently execute an operational change.

### 4.4 Financial Escalation

Examples:

- Additional freight expenditure.
- Air-freight upgrade.
- Expedite charges.
- Demurrage or detention commitments.
- Inventory procurement.
- Alternative supplier costs.
- Budget reallocation.
- Other financial commitments.

**Escalation owner:** Authorised finance, procurement or budget approver, according to the applicable delegation policy.

The agent may calculate estimated costs and available budget but cannot approve spending.

### 4.5 Customer and Service Escalation

Examples:

- Potential SLA breach.
- Delivery commitment revision.
- Partial fulfilment proposal.
- Customer penalty exposure.
- Conflicting customer service and cost priorities.

**Escalation owner:** Authorised customer service, account management or commercial personnel.

Agents may prepare evidence and proposed responses but must not make unauthorised external commitments or admissions of liability.

## 5. Escalation and Approval Matrix

| Scenario | Required owner | Agent permission |
|---|---|---|
| Suspected cold-chain excursion | Qualified quality/cold-chain owner | Investigate and escalate |
| Product safety concern | Qualified safety owner | Preserve evidence and escalate |
| Customs hold | Compliance owner | Investigate and escalate |
| Customs filing or clearance | Authorised customs personnel | No execution |
| Carrier or route change | Operations approver | Recommend only |
| Shipment expedite booking | Logistics approver | Recommend only |
| Inventory transfer | Inventory/operations approver | Recommend only |
| Supplier procurement | Procurement approver | Recommend only |
| Additional freight spending | Finance/budget approver | Calculate and recommend |
| SLA or customer commitment change | Customer service/commercial approver | Assess and recommend |
| Budget approval | Authorised finance approver | No approval authority |
| Unresolved conflicting evidence | Relevant operational owner | Investigate and escalate |

The exact approver must be determined by the organisation's authorised responsibility structure.

This matrix does not assign actual employee names or financial approval limits.

## 6. Escalation Priority

Cargo AI should prioritise escalations according to safety, compliance and business impact.

### Priority 1 – Immediate Safety or Compliance Concern

Examples:

- Suspected temperature excursion.
- Potential product-safety incident.
- Critical compliance issue.
- Unauthorised release or handling concern.

The agent must promptly preserve available evidence and escalate to the qualified owner.

Commercial optimisation must not delay a necessary safety escalation.

### Priority 2 – Critical Operational Impact

Examples:

- Imminent production interruption.
- Critical stock-out.
- Major shipment disruption.
- Severe delivery risk affecting important commitments.

Escalate to the relevant operations owner with supporting evidence.

### Priority 3 – Financial or Service Decision

Examples:

- Expedite expenditure.
- Alternative freight selection.
- SLA penalty exposure.
- Budget-constrained mitigation.

Prepare a comparison and request the appropriate approval.

### Priority 4 – Routine Review

Examples:

- Minor data discrepancies.
- Non-critical tracking gaps.
- Routine inventory observations.
- Recommendations without immediate operational impact.

Record and route these through the appropriate review process.

These priorities are guidance categories, not a replacement for actual emergency response procedures.

## 7. Approval Request Structure

Every approval request must contain sufficient information for a human approver to make an informed decision.

Required fields:

1. Approval request ID.
2. Investigation or workflow ID.
3. Related shipment, order, SKU or purchase order IDs.
4. Request category.
5. Proposed action.
6. Reason for the request.
7. Business impact.
8. Supporting evidence.
9. Source references.
10. Estimated cost, where applicable.
11. Budget impact, where applicable.
12. Operational and capacity constraints.
13. Safety or compliance implications.
14. Assumptions and uncertainties.
15. Requesting agent or system.
16. Required approval owner.
17. Request timestamp.
18. Current approval status.

Sensitive information must be handled according to applicable access and data-protection requirements.

## 8. Approval Status and Decision Handling

Every approval request must have an explicit status.

### 8.1 Pending

The request has been submitted but no final decision has been received.

The agent must not execute the proposed action.

### 8.2 Approved

The authorised approver has explicitly accepted the request.

The approval must be checked for:

- Correct request ID.
- Correct proposed action.
- Correct related shipment or business object.
- Correct approval owner.
- Approval timestamp.
- Any conditions or limitations.

Approval for one action must not be treated as approval for unrelated actions.

### 8.3 Rejected

The authorised approver has declined the request.

**A rejected request must not be executed.**

The agent must:

- Record the rejection.
- Preserve the approver's decision.
- Record the reason if provided.
- Stop the rejected action.
- Reassess the investigation if appropriate.
- Prepare an alternative recommendation or close the request.

The agent must never bypass rejection by automatically resubmitting the same action through another workflow.

### 8.4 Cancelled

The request has been withdrawn by an authorised party or is no longer applicable.

The agent must not execute a cancelled request.

### 8.5 Expired or Timed Out

No valid decision was received within the applicable approval period.

The request must remain unapproved.

The agent should notify or escalate to the appropriate owner according to the configured workflow.

Timeout must never be interpreted as approval.

## 9. Rejected Approval Handling

When an approver rejects a request, Cargo AI must follow a controlled recovery process.

**Step 1 – Record the decision**

Save the request ID, approver, rejection status, timestamp and reason if available.

**Step 2 – Stop the proposed action**

Do not call the execution tool or continue the restricted operation.

**Step 3 – Reassess the original recommendation**

Check whether the rejection identifies:

- Excessive cost.
- Insufficient budget.
- Capacity constraints.
- Compliance concerns.
- Incorrect assumptions.
- Missing evidence.
- Operational infeasibility.

**Step 4 – Identify alternatives**

Where appropriate, compare other feasible options.

**Step 5 – Present a revised recommendation**

Explain what changed and why the alternative may be more suitable.

**Step 6 – Request fresh approval if necessary**

A revised proposal must receive a new explicit approval decision.

**Step 7 – Close when no alternative exists**

If no acceptable alternative is available, close the recommendation and report the unresolved risk.

A rejected request must never be converted into an approved request by changing its status without an authorised decision.

## 10. Approval Evidence and Audit Logging

Every approval request must maintain an auditable record.

The record should include:

- Request ID.
- Investigation ID.
- Proposed action.
- Requesting agent.
- Evidence references.
- Approver identity or authorised role.
- Decision.
- Decision reason.
- Decision timestamp.
- Conditions attached to approval.
- Execution status, if a separately authorised execution takes place.
- Result or failure details.

### 10.1 Evidence Preservation

Evidence used to support an approval should be preserved with its source and observation timestamp.

The agent should distinguish:

- Confirmed evidence.
- Historical information.
- Estimated values.
- Unverified observations.
- Conflicting evidence.

### 10.2 Audit Integrity

Approval records must not be silently overwritten.

If a decision changes through an authorised process, the system should preserve the earlier decision and record the new decision as a separate event.

## 11. Approval Scope and Action Restrictions

Approval is valid only for the specific action and scope that was authorised.

For example:

- Approval for one shipment does not approve another shipment.
- Approval for a cost estimate does not authorise spending.
- Approval for a route recommendation does not automatically authorise a booking.
- Approval for a stock review does not authorise inventory transfer.
- Approval for one supplier does not approve all suppliers.
- Approval for a specific quantity does not authorise a larger quantity.

The system should validate the approval against the proposed execution parameters before any permitted action is considered.

## 12. Human Approval Workflow

Cargo AI should use the following controlled workflow.

1. Investigate the issue.
2. Validate the evidence.
3. Identify the required decision.
4. Determine the appropriate approval category.
5. Identify the authorised approval owner.
6. Prepare the recommendation.
7. Generate an approval request.
8. Record the request and supporting evidence.
9. Pause the restricted workflow.
10. Receive an explicit human decision.
11. Validate the decision and its scope.
12. If approved, proceed only through an authorised execution process.
13. If rejected, stop and revise or close.
14. If pending or timed out, retain the paused state and escalate as necessary.
15. Record the final outcome.

## 13. LangGraph Checkpointing and Workflow Recovery

Cargo AI uses stateful agent orchestration.

Approval requests must be integrated with workflow checkpointing so that investigations can resume safely.

### 13.1 Before Approval

The workflow should preserve:

- Investigation objective.
- Related shipment and order IDs.
- Retrieved evidence.
- Risk assessment.
- Cost calculations.
- Proposed mitigation.
- Approval request ID.
- Current workflow stage.

### 13.2 While Waiting

The workflow should remain paused at the approval boundary.

It must not repeatedly execute the restricted action or create duplicate approval requests.

### 13.3 After Approval

The system should restore the correct investigation state and validate the returned decision before proceeding.

### 13.4 After Rejection

The system should resume in a rejection-handling state.

The rejected action must remain blocked.

### 13.5 After Interruption

If the workflow is interrupted, it should recover from its last valid checkpoint.

It must retrieve the existing approval status rather than assume that the request was approved or create a duplicate request automatically.

### 13.6 Session Isolation

Approval records and workflow checkpoints must be associated with the correct investigation or conversation thread.

One user's approval must never be applied to another user's investigation.

## 14. Approval Failure and Unavailable Approver

If the approval service or authorised approver is unavailable:

- Preserve the approval request.
- Retain the supporting evidence.
- Mark the request as pending or unavailable.
- Notify the relevant owner through an authorised process.
- Pause the restricted action.
- Avoid unlimited retries.
- Resume only after receiving a valid decision.

The system must not treat service failure, timeout or missing approver response as permission to execute.

## 15. Example – Expedite Approval

Consider the Cargo AI scenario involving five at-risk shipments.

Only two expedite slots and two customer service coordinators are available.

A proposed expedite action requires:

- Shipment identity validation.
- Business impact assessment.
- Expected time benefit.
- Estimated incremental freight cost.
- Available budget verification.
- Expedite slot availability.
- Operational approval.
- Financial approval where expenditure requires it.

Cargo AI prepares the recommendation and submits an approval request.

Possible outcomes:

**Approved:** The workflow records the decision and permits only the separately authorised execution process within the approved scope.

**Rejected:** The proposed expedite action is blocked. The agent investigates other mitigation options.

**Pending:** The agent preserves the investigation state and waits for an authorised decision.

**Approver unavailable:** The action remains blocked and the request is escalated.

The agent must not independently book a slot or commit expenditure.

Safety and cold-chain concerns must be escalated to qualified owners regardless of commercial prioritisation.

## 16. Example – Cold-Chain Escalation

Shipment S003 has a suspected temperature excursion.

Cargo AI should:

1. Retrieve shipment and SKU details.
2. Retrieve available temperature-monitoring evidence.
3. Record the observation time, source and data quality.
4. Identify missing or conflicting temperature information.
5. Preserve relevant tracking and shipment evidence.
6. Escalate to the qualified quality or cold-chain owner.
7. Record the escalation request.
8. Keep the product disposition decision under qualified human authority.

The agent must not declare the goods safe or unsafe, authorise release or independently determine product suitability.

## 17. Example – Inventory Transfer Rejection

Hub N has a shortage of a required SKU.

Cargo AI identifies potential inventory at Hub W and prepares a transfer recommendation.

The proposal is rejected because the source hub must retain its own operational inventory buffer.

Cargo AI must:

1. Record the rejection and reason.
2. Block the proposed transfer.
3. Recalculate the shortage risk.
4. Investigate approved suppliers.
5. Review incoming purchase orders.
6. Compare alternative replenishment options.
7. Prepare a revised recommendation or report that no suitable option exists.

The rejected transfer must not be executed.

## 18. Agent Responsibilities

### Shipment Investigation Agent

May investigate shipment disruptions, identify evidence and prepare operational escalation requests.

### Risk Assessment Agent

May assess risk, prioritise affected shipments and identify safety, compliance and service concerns.

### Inventory & Sourcing Agent

May calculate inventory risk, investigate approved suppliers and prepare inventory transfer recommendations.

### Mitigation Planning Agent

May compare mitigation options, estimate costs, check budget constraints and prepare approval requests.

### Orchestration Layer

LangGraph should:

- Manage workflow state.
- Route requests to the appropriate approval stage.
- Pause restricted actions.
- Store checkpoints.
- Resume after valid decisions.
- Handle rejection and timeout branches.
- Prevent duplicate execution.
- Preserve audit information.

No agent or orchestration component may bypass the approval policy.

## 19. Prohibited Actions

Cargo AI must never independently:

- Approve financial expenditure.
- Commit to freight spending.
- Book or expedite shipments.
- Change carrier or route.
- Create or approve purchase orders.
- Execute inventory transfers.
- Allocate or reserve stock.
- Submit customs declarations.
- Clear customs holds.
- Release cold-chain goods.
- Declare goods safe or unsafe.
- Approve unverified product substitutions.
- Send external customer commitments without authorisation.
- Treat rejection or timeout as approval.
- Modify approval records to create an appearance of authorisation.

## 20. Escalation Record and Reporting

Management reports should include:

- Total escalation requests.
- Requests by category.
- Pending approvals.
- Approved requests.
- Rejected requests.
- Cancelled or expired requests.
- Average approval turnaround time, where timestamps exist.
- Financial exposure awaiting approval.
- Operational actions awaiting approval.
- Critical safety and compliance escalations.
- Unresolved risks.
- Repeated approval failures.

Reports must distinguish between approved actions and recommendations that remain unapproved.

## 21. Key Decision Principles

1. Escalate safety, cold-chain and compliance concerns to qualified owners.
2. Route financial commitments and operational changes to authorised approvers.
3. Record request, evidence, approver, decision and timestamp.
4. A rejected request must not be executed; revise or close the recommendation.
5. Pending or timed-out approvals are not approvals.
6. Approval must apply to the exact action and scope.
7. Preserve investigation state through checkpointing.
8. Prevent duplicate requests and duplicate execution.
9. Preserve approval history and audit evidence.
10. Never bypass human authority through autonomous agent execution.

## 22. Document Limitations

This document provides synthetic classroom guidance for implementing human-in-the-loop controls in Cargo AI.

It does not define actual employee roles, financial approval thresholds, emergency response contacts or company-specific delegation limits.

Those details must be configured using authorised organisational policies before any real operational deployment.

**End of Document – Escalation and Human Approval Matrix**