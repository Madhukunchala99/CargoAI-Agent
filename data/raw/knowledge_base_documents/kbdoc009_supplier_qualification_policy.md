# Supplier Qualification Policy

**Document ID:** KBDOC009  
**Version:** 1.0  
**Document Type:** Supplier Policy  
**Source:** Synthetic Classroom Material  
**Project:** Cargo AI – Agentic Supply Chain Disruption and Shipment Risk Intelligence System

---

## 1. Purpose

This document defines the procedure for identifying, validating and evaluating suppliers before they are considered for alternative sourcing or procurement recommendations.

Its purpose is to ensure that supplier recommendations are based on verified supplier identity, qualification status, SKU compatibility, site applicability, lead time, capacity, reliability and current approval validity.

Cargo AI must distinguish between approved, conditional, unverified and otherwise unsuitable suppliers.

This document provides synthetic classroom guidance. It does not replace the organisation's actual procurement policies or supplier approval process.

## 2. Scope

This policy applies to supplier evaluation activities across all three Cargo AI hubs:

- **Hub W – Mumbai Gateway:** Imported electronic components and machinery parts.
- **Hub S – Chennai:** Automotive parts and production support.
- **Hub N – Delhi NCR:** Regional distribution, consumer goods and temperature-sensitive products.

It applies when:

- Existing suppliers experience delivery delays.
- Inventory shortages require alternative sourcing.
- A purchase order is at risk.
- Additional supplier capacity is required.
- A sourcing recommendation is being prepared.
- Procurement teams need to compare supplier options.

A supplier's presence in the supplier master does not automatically mean that the supplier is approved for every SKU, hub or procurement requirement.

## 3. Supplier Identity Verification

Before evaluating a supplier, Cargo AI must confirm the supplier's identity.

Relevant fields may include:

- Supplier ID.
- Supplier name.
- Supplier country.
- Supplier qualification status.
- Supported SKU references.
- Lead time.
- Capacity.
- Reliability score.
- Applicable hub or site information, where available.
- Qualification validity information, where available.

The supplier ID should be used as the primary reference when connecting supplier records with purchase orders and sourcing information.

### 3.1 Supplier Record Consistency

The system should verify:

1. The supplier exists in the supplier master.
2. The supplier ID is valid.
3. The supplier record contains the necessary information.
4. The supplier's qualification status is identifiable.
5. The requested SKU is supported by the supplier's record.
6. The required delivery site is within the supplier's approved scope.

If supplier identity or supporting information cannot be verified, the supplier must not be presented as an approved sourcing option.

## 4. Supplier Qualification Status

Supplier qualification status determines whether a supplier may be considered for an approved sourcing recommendation.

### 4.1 Approved Supplier

An approved supplier has a recorded qualification status of Approved.

However, the agent must still verify:

- Required SKU applicability.
- Required site or hub applicability.
- Qualification validity.
- Lead time.
- Available capacity.
- Any additional applicable procurement restrictions.

An Approved status alone does not prove that the supplier can fulfil a specific order.

### 4.2 Conditional Supplier

A Conditional supplier has an incomplete, restricted or otherwise conditional qualification status.

Cargo AI must:

- Identify the supplier as Conditional.
- Preserve the recorded qualification status.
- Explain the qualification limitation.
- Avoid presenting the supplier as fully approved.
- Escalate for authorised procurement review where relevant.

Conditional suppliers must not be recommended as approved suppliers.

### 4.3 Unverified Supplier

An unverified supplier is one for which the available evidence does not establish an acceptable qualification status.

Examples include:

- Missing supplier records.
- Conflicting supplier identity information.
- Missing qualification evidence.
- Unknown approval validity.
- Unverified SKU or site applicability.

Such suppliers must not be represented as approved.

### 4.4 Qualification Status Principles

| Supplier status | Cargo AI treatment |
|---|---|
| Approved | Eligible for further suitability checks |
| Conditional | Flag for authorised review; not approved |
| Unverified | Do not recommend as approved |
| Missing or conflicting | Escalate for verification |

## 5. SKU Applicability Validation

Supplier capability must be checked against the exact SKU required.

Cargo AI should verify:

- Requested SKU ID.
- Supplier-supported SKU references.
- Product category.
- Product description.
- Handling requirements.
- Compatibility information, where relevant.

A supplier approved for one SKU must not automatically be treated as approved for another SKU.

### 5.1 SKU Compatibility

If an alternative SKU is being considered, the system must check the documented compatibility relationship.

It should also verify:

- Product specifications.
- Functional compatibility.
- Handling requirements.
- Required quality approvals.
- Site applicability.

The system must not invent substitute products or recommend unverified substitutions.

### 5.2 Missing SKU Information

If supplier-to-SKU applicability is missing or unclear, Cargo AI must identify the gap.

It should not infer approval merely because the supplier operates in the same product category.

## 6. Site and Hub Applicability

Supplier approval may depend on the intended receiving site.

Cargo AI should identify the required destination:

- Hub W.
- Hub S.
- Hub N.

The system should verify whether the supplier is authorised or otherwise eligible to serve the required site.

Relevant information may include:

- Approved delivery locations.
- Site-specific qualification.
- Warehouse receiving requirements.
- Transportation feasibility.
- Applicable quality or handling requirements.

If site applicability is not present in the available records, the system must report it as unverified.

A supplier's ability to deliver to one hub does not automatically establish eligibility to deliver to another hub.

## 7. Lead-Time Assessment

Supplier lead time represents the expected time required to fulfil a sourcing requirement.

Cargo AI should retrieve the recorded lead time and compare it with the required delivery date.

### 7.1 Basic Lead-Time Calculation

Estimated Arrival Date = Purchase Order Date + Supplier Lead Time

This calculation is a planning estimate, not a confirmed delivery commitment.

### 7.2 Delivery Requirement Comparison

The system should compare:

- Current date or planning reference date.
- Supplier lead time.
- Required receiving date.
- Customer delivery commitment.
- Production or inventory requirement date.

A supplier may be qualified but unsuitable for an urgent requirement if its lead time exceeds the available time.

### 7.3 Lead-Time Uncertainty

Historical or master-data lead times may not reflect current operating conditions.

Cargo AI should distinguish:

- Recorded standard lead time.
- Confirmed supplier delivery commitment.
- Estimated lead time.
- Unknown current availability.

The system must not claim that a supplier can meet a delivery date without supporting evidence.

## 8. Supplier Capacity Assessment

A qualified supplier must also have sufficient capacity for the requested quantity.

Relevant checks include:

- Recorded supplier capacity.
- Required order quantity.
- Existing commitments, where available.
- Current purchase orders.
- Production or dispatch availability.
- Delivery constraints.

### 8.1 Capacity Comparison

The system may compare:

Required Quantity versus Verified Available Capacity

If the available capacity is insufficient, the supplier must not be presented as capable of fulfilling the full requirement.

### 8.2 Capacity Limitations

A capacity value in a supplier master record may represent a reference capability rather than current available stock or production capacity.

Cargo AI must not treat a recorded capacity figure as a live availability confirmation.

If current available capacity is unknown, report it as unknown and request verification.

### 8.3 Partial Supply

Where full quantity cannot be supplied by one supplier, Cargo AI may analyse whether multiple suppliers could collectively meet the requirement.

Before presenting such a proposal, it must verify:

- Each supplier's qualification.
- SKU applicability.
- Site applicability.
- Quantity feasibility.
- Lead-time compatibility.
- Handling requirements.
- Procurement restrictions.

Any split-order arrangement requires authorised procurement review.

## 9. Supplier Reliability Assessment

Supplier reliability is an important factor when comparing sourcing alternatives.

Cargo AI may use the recorded supplier reliability score as an initial comparison indicator.

It should consider:

- Recorded reliability score.
- Historical purchase order performance, where available.
- Delivery delays.
- Incomplete deliveries.
- Supplier-related disruptions.
- Data quality and observation coverage.

### 9.1 Reliability Interpretation

A reliability score is a reference indicator, not a guarantee of future performance.

The system should avoid claiming that a supplier will definitely deliver on time based only on a historical or recorded score.

### 9.2 Evidence-Based Comparison

Where purchase order history is available, Cargo AI may analyse:

- Expected delivery date.
- Actual receipt information, where available.
- Order status.
- Quantity ordered.
- Quantity received, where available.

If actual receipt dates or quantities are unavailable, the system must state that supplier delivery performance cannot be fully assessed.

## 10. Supplier Qualification Validity

Supplier approval may be subject to validity dates, review dates or qualification renewal requirements.

Cargo AI should check:

- Qualification effective date.
- Qualification expiry date.
- Last review date.
- Current qualification status.
- Applicable site and SKU restrictions.
- Supporting approval evidence.

### 10.1 Expired Qualification

If the available qualification evidence is expired, the system must not assume that the supplier remains approved.

The supplier should be flagged for verification.

### 10.2 Missing Validity Information

If validity information is not available, Cargo AI should report that current approval validity cannot be confirmed from the available data.

It must not invent an expiry date or assume indefinite approval.

## 11. Alternative Supplier Identification

When an existing supplier cannot meet a requirement, Cargo AI may identify alternative suppliers.

The following sequence should be followed:

1. Identify the required SKU.
2. Identify the required quantity.
3. Identify the receiving hub.
4. Identify the required delivery date.
5. Retrieve suppliers associated with the required SKU.
6. Check supplier qualification status.
7. Exclude Conditional and unverified suppliers from approved recommendations.
8. Verify site applicability.
9. Compare lead time.
10. Assess available capacity.
11. Review reliability.
12. Check product handling and quality requirements.
13. Compare estimated costs, where available.
14. Prepare a sourcing comparison for procurement review.

An alternative supplier should only be described as eligible when the necessary qualification and suitability checks are supported by evidence.

## 12. Supplier Comparison Framework

Cargo AI should compare eligible suppliers using consistent criteria.

| Evaluation factor | Assessment |
|---|---|
| Supplier identity | Verified supplier ID and name |
| Qualification | Approved status and current validity |
| SKU applicability | Required SKU supported |
| Site applicability | Required hub or site verified |
| Lead time | Suitable for required delivery date |
| Capacity | Sufficient verified available capacity |
| Reliability | Recorded reliability and available history |
| Product handling | Requirements can be met |
| Cost | Available price or cost evidence |
| Procurement restrictions | Applicable policy checks completed |

### 12.1 Comparison Principles

- Qualification is a mandatory eligibility check.
- A lower price must not override qualification requirements.
- A high reliability score must not replace capacity verification.
- A short lead time must not override product compatibility.
- Missing information must be reported.
- Unverified suppliers must not be ranked as approved options.

## 13. Stock-Out and Production Impact

Supplier qualification should be evaluated in the context of the operational requirement.

Cargo AI should retrieve relevant inventory information and determine whether sourcing is necessary.

### 13.1 Inventory Assessment

Available Inventory = On-hand Quantity − Reserved Quantity

The system should consider:

- Required quantity.
- Available inventory.
- Reserved inventory.
- Incoming purchase orders.
- Expected replenishment dates.
- Hub-level stock requirements.
- Production requirements, where available.

### 13.2 Stock-Cover Assessment

Where reliable demand information exists:

Stock Cover = Available Inventory / Average Daily Demand

The result estimates how long available inventory may support demand.

If demand information is unavailable or unreliable, Cargo AI must not invent a stock-cover estimate.

### 13.3 Sourcing Urgency

A sourcing requirement may become urgent when:

- Available stock is insufficient.
- Incoming replenishment is delayed.
- Production requirements are approaching.
- Customer orders are at risk.
- Existing suppliers cannot fulfil the required quantity.

Cargo AI should explain the operational reason for sourcing rather than recommending an alternative supplier without context.

## 14. Procurement and Cost Considerations

Supplier evaluation may include cost comparisons.

Relevant fields may include:

- Unit cost.
- Required quantity.
- Estimated purchase value.
- Transportation cost.
- Additional handling expenses.
- Applicable taxes or charges, where verified.
- Budget availability.

### 14.1 Estimated Purchase Value

Estimated Purchase Value = Required Quantity × Verified Unit Cost

This is an estimate and does not represent an approved purchase commitment.

### 14.2 Cost Comparison

Cargo AI may compare supplier alternatives based on available cost information.

It should distinguish between:

- Recorded unit cost.
- Estimated transportation cost.
- Additional handling cost.
- Unverified cost assumptions.
- Confirmed commercial quotations.

The system must not invent supplier quotations or treat historical prices as confirmed current prices.

### 14.3 Budget Validation

Where a logistics or procurement budget applies, the system should check:

- Allocated budget.
- Actual expenditure.
- Committed costs.
- Available budget.
- Estimated additional sourcing cost.

A sourcing option exceeding available budget must be flagged for review.

Cargo AI must not approve additional spending.

## 15. Supplier Investigation Workflow

Cargo AI should use the following procedure when investigating an alternative supplier.

**Step 1 – Identify the requirement**

Retrieve the SKU, required quantity, receiving hub and required delivery date.

**Step 2 – Review current inventory**

Check available quantity, reserved stock and incoming purchase orders.

**Step 3 – Identify the sourcing problem**

Determine whether the issue relates to stock-out risk, supplier delay, insufficient capacity or another constraint.

**Step 4 – Retrieve supplier records**

Identify suppliers associated with the required SKU.

**Step 5 – Validate qualification**

Confirm supplier identity and qualification status.

**Step 6 – Verify SKU and site applicability**

Check whether the supplier is eligible for the exact SKU and required receiving site.

**Step 7 – Assess lead time**

Compare supplier lead time with the required date.

**Step 8 – Assess capacity**

Determine whether sufficient capacity is verified.

**Step 9 – Review reliability**

Compare recorded reliability and available purchase order history.

**Step 10 – Evaluate handling and quality**

Verify applicable product requirements.

**Step 11 – Compare costs and budget**

Calculate estimated sourcing costs using available evidence.

**Step 12 – Prepare recommendations**

Present eligible options, limitations, assumptions and unresolved questions.

**Step 13 – Request procurement approval**

Send the proposed sourcing option to authorised procurement personnel.

**Step 14 – Record the decision**

Preserve approval status and the evidence supporting the final authorised decision.

## 16. Example Investigation

Consider a hypothetical stock-out risk at Hub S – Chennai.

The required automotive component is associated with an existing supplier whose delivery is delayed.

Cargo AI should:

1. Identify the required SKU.
2. Check available inventory at Hub S.
3. Review reserved stock and incoming purchase orders.
4. Determine the quantity shortfall.
5. Identify alternative suppliers supporting the SKU.
6. Verify supplier qualification status.
7. Exclude Conditional suppliers from approved recommendations.
8. Verify site applicability.
9. Compare recorded lead times.
10. Assess supplier capacity.
11. Review reliability information.
12. Compare verified unit costs.
13. Check available budget.
14. Prepare an evidence-based sourcing comparison.
15. Submit the recommendation for procurement approval.

If an alternative supplier has an Approved status but its current capacity is unknown, Cargo AI must identify the supplier as qualified for further evaluation while clearly stating that fulfilment capacity remains unverified.

It must not claim that the supplier can fulfil the order until capacity is confirmed.

## 17. Relevant Cargo AI Data Sources

| Dataset | Application |
|---|---|
| Supplier Records | Supplier identity, qualification, lead time, capacity and reliability |
| SKU Master | SKU identity, category and product compatibility |
| Inventory Records | Hub-level stock and available quantity |
| Purchase Orders | Existing supplier orders and expected deliveries |
| Shipment Master | Transportation and shipment relationships |
| Carrier Records | Transportation provider information |
| Lane/Port Records | Transportation route references |
| Freight Rate Records | Available transportation cost references |
| Logistics Budgets | Available budget and committed expenditure |
| Customer Orders & SLA | Customer delivery requirements |
| Knowledge Base Index | Applicable procurement and supplier policies |

Cargo AI must report missing supplier approval, capacity or site applicability information rather than assuming it exists.

## 18. Agent Responsibilities and Restrictions

### Shipment Investigation Agent

May:

- Identify supplier-related shipment delays.
- Review associated purchase orders.
- Correlate shipment status with supplier delivery information.

### Risk Assessment Agent

May:

- Identify stock-out exposure.
- Assess production and customer impact.
- Prioritise sourcing-related operational risks.

### Inventory & Sourcing Agent

May:

- Retrieve supplier records.
- Verify supplier qualification status.
- Check SKU applicability.
- Review lead time and capacity.
- Compare eligible supplier alternatives.
- Prepare sourcing recommendations.

### Mitigation Planning Agent

May:

- Compare sourcing alternatives with other mitigation options.
- Assess estimated costs and budget constraints.
- Identify approval requirements.
- Prepare a recommendation for authorised review.

### Prohibited Actions

No agent may:

- Treat a Conditional supplier as fully approved.
- Treat an unverified supplier as approved.
- Invent supplier qualification evidence.
- Assume SKU compatibility.
- Assume site approval.
- Claim unverified capacity is available.
- Make unsupported delivery commitments.
- Create or approve purchase orders.
- Commit expenditure.
- Change supplier arrangements without authorisation.
- Bypass procurement or quality controls.

## 19. Escalation Conditions

Escalation to authorised procurement or relevant quality personnel is required when:

- Supplier qualification status is missing or conflicting.
- A supplier is Conditional.
- Qualification validity cannot be established.
- SKU applicability is unclear.
- Site applicability is unverified.
- Available supplier capacity is insufficient or unknown.
- Lead time cannot meet the required date.
- Supplier reliability information is incomplete.
- Product handling requirements cannot be verified.
- Alternative SKU compatibility is uncertain.
- Sourcing cost exceeds the available budget.
- Procurement approval is required.
- No suitable approved supplier is available.

The escalation should include the required SKU, quantity, hub, delivery date, inventory position, supplier options, qualification evidence, lead-time assessment, capacity status, estimated cost and unresolved issues.

## 20. Key Decision Principles

1. Confirm supplier identity and qualification status.
2. Check approval for the required SKU and site.
3. Review lead time, capacity, reliability and current validity.
4. Conditional or unverified suppliers must not be recommended as approved.
5. Do not treat historical lead time or recorded capacity as live confirmation.
6. Do not invent supplier approval, availability or quotations.
7. Compare sourcing options using consistent evidence.
8. Consider inventory, production and customer impact.
9. Escalate missing qualification or capability information.
10. Procurement approval remains with authorised personnel.

## 21. Document Limitations

This document provides synthetic classroom guidance for supplier qualification and alternative sourcing.

It does not establish actual supplier contracts, approved supplier lists, commercial terms, qualification certificates, site approvals or procurement authority limits.

All actual supplier approvals and purchasing decisions must be verified through authorised organisational records and personnel.

**End of Document – Supplier Qualification Policy**