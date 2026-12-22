# Alternative Sourcing and Substitution Policy

**Document ID:** KBDOC010  
**Version:** 1.0  
**Document Type:** Procurement and Substitution Policy  
**Source:** Synthetic Classroom Material  
**Project:** Cargo AI – Agentic Supply Chain Disruption and Shipment Risk Intelligence System

---

## 1. Purpose

This document establishes the procedure for evaluating alternative sourcing options and product substitutions when the originally required SKU is unavailable, delayed, insufficient or unsuitable for an operational requirement.

It guides Cargo AI in identifying eligible suppliers, validating SKU compatibility, checking product specifications, assessing procurement constraints and preparing evidence-based sourcing recommendations.

The objective is to reduce stock-out and production disruption risks without introducing unverified products or unauthorised substitutions.

This document is synthetic classroom guidance. It does not replace actual engineering specifications, product approvals or procurement policies.

## 2. Scope

This policy applies to alternative sourcing and substitution investigations across:

- **Hub W – Mumbai Gateway:** Electronic components and machinery parts.
- **Hub S – Chennai:** Automotive parts and production support.
- **Hub N – Delhi NCR:** Consumer goods and temperature-sensitive products.

It applies when:

- The original SKU is unavailable.
- An existing supplier cannot meet the required quantity.
- A purchase order is delayed.
- Available inventory is insufficient.
- A production requirement is at risk.
- A compatible alternative is being considered.
- A sourcing recommendation requires procurement or engineering approval.

Alternative sourcing and product substitution are separate decisions. An alternative supplier may supply the exact original SKU, while a substitution involves a different SKU that must be formally approved as compatible.

## 3. Definitions

### 3.1 Exact SKU

An exact SKU is the same product identifier requested by the customer, production requirement or purchase order.

Sourcing the exact SKU from another qualified supplier does not automatically require a product substitution decision, but supplier and product approval requirements still apply.

### 3.2 Alternative Supplier

An alternative supplier is another supplier that may be eligible to provide the exact required SKU.

The supplier must pass qualification, SKU applicability, site applicability and fulfilment checks.

### 3.3 Compatible SKU

A compatible SKU is a different product identifier that has been formally approved as an acceptable substitute for the original SKU.

Similarity in name, description, category or appearance does not establish compatibility.

### 3.4 Product Substitution

Product substitution is the replacement of the originally required SKU with another SKU under an authorised engineering, quality and procurement decision process.

Cargo AI may identify documented compatibility relationships but cannot independently approve a substitution.

## 4. Identify the Original Requirement

Before searching for alternatives, Cargo AI must establish the exact requirement.

Relevant information includes:

- Original SKU ID.
- Product name.
- Product description.
- Product category.
- Required quantity.
- Required hub or receiving site.
- Required delivery date.
- Product specifications.
- Handling requirements.
- Associated customer order or production requirement.
- Existing supplier and purchase order, where applicable.

The original requirement must be retained throughout the investigation.

The system must not replace or modify the original SKU identifier merely because an alternative appears similar.

## 5. Exact SKU Sourcing

The first sourcing preference should be to identify a qualified supplier capable of providing the exact original SKU.

Cargo AI should:

1. Retrieve the original SKU.
2. Identify suppliers associated with that exact SKU.
3. Verify supplier identity.
4. Check supplier qualification status.
5. Confirm site applicability.
6. Review supplier capacity.
7. Evaluate lead time.
8. Check minimum order quantity.
9. Review available cost information.
10. Prepare an eligible sourcing comparison.

The exact SKU should remain the preferred requirement unless an authorised decision establishes another option.

## 6. Compatible SKU Identification

If the exact SKU cannot be sourced within the required timeframe, Cargo AI may investigate formally documented compatible alternatives.

The system should retrieve:

- Original SKU ID.
- Candidate alternative SKU ID.
- Recorded compatibility relationship.
- Source of compatibility information.
- Approval status.
- Applicable product specifications.
- Relevant engineering or quality documentation.
- Effective date and validity, where available.

### 6.1 Compatibility Verification

A compatibility relationship in a dataset may be used as a reference for further investigation.

Before recommending substitution, the system must establish that the relationship is formally approved and applicable to the intended use.

A dataset reference alone must not be treated as complete engineering or procurement approval unless the required authority and approval evidence are available.

### 6.2 Missing Compatibility Information

If no documented compatibility relationship exists, Cargo AI must report that compatibility is unverified.

It must not:

- Guess a compatible SKU.
- Infer compatibility from product names.
- Use similar descriptions as proof.
- Assume products in the same category are interchangeable.
- Generate new compatibility relationships without evidence.

## 7. Product Specification Validation

Before a substitute can be considered, its product specifications must be compared with the original requirement.

Relevant specification fields may include:

- Product dimensions.
- Material composition.
- Electrical characteristics.
- Mechanical properties.
- Performance ratings.
- Functional requirements.
- Interface or connector type.
- Operating conditions.
- Quality requirements.
- Manufacturer specifications.

The applicable checks depend on the product category and its intended application.

### 7.1 Specification Comparison

The system should identify:

- Matching specifications.
- Differences.
- Missing specifications.
- Unverified specifications.
- Critical incompatibilities.
- Approval evidence.

A missing specification must not be treated as a matching specification.

### 7.2 Technical Suitability

A product may have a similar description but different functional characteristics.

Cargo AI must not decide that a product is technically interchangeable based solely on:

- Similar product names.
- Similar SKU numbers.
- Similar categories.
- Similar dimensions.
- Similar supplier descriptions.

Technical suitability must be established through authorised engineering or quality review.

## 8. Product Handling Constraints

Alternative products must also satisfy applicable handling and storage requirements.

Cargo AI should compare:

- Temperature-control requirements.
- Fragility.
- Packaging requirements.
- Storage conditions.
- Moisture sensitivity.
- Handling restrictions.
- Transportation requirements.
- Special quality or compliance requirements.

### 8.1 Temperature-Sensitive Products

For temperature-sensitive products, the system must verify the authorised product-specific temperature range and applicable handling instructions.

A substitute must not inherit the original product's temperature requirements without verification.

### 8.2 Fragile Products

For fragile products, the system should verify packaging, loading, handling and transportation requirements.

### 8.3 Missing Handling Information

If the alternative product's handling requirements are missing or conflicting, Cargo AI must flag the issue and request qualified review.

It must not assume that the original SKU's handling instructions apply to the substitute.

## 9. Supplier Qualification

Every sourcing option must satisfy the applicable supplier qualification requirements.

Cargo AI should verify:

- Supplier ID and identity.
- Qualification status.
- Current approval validity.
- Required SKU applicability.
- Required site or hub applicability.
- Any supplier restrictions.

### 9.1 Approved Suppliers

An Approved supplier may proceed to further suitability evaluation, subject to SKU, site, capacity and validity checks.

### 9.2 Conditional Suppliers

Conditional suppliers must not be presented as fully approved alternatives.

They require authorised review.

### 9.3 Unverified Suppliers

Suppliers with missing or uncertain qualification evidence must not be recommended as approved sourcing options.

## 10. Supplier Capacity and Availability

A qualified supplier must also be capable of meeting the required quantity.

Cargo AI should review:

- Recorded supplier capacity.
- Required quantity.
- Current available capacity, where verified.
- Existing supplier commitments.
- Expected fulfilment quantity.
- Delivery schedule.

A recorded supplier capacity figure does not necessarily represent live available capacity.

If current availability cannot be confirmed, the system must clearly state that fulfilment capacity remains unverified.

### 10.1 Partial Quantity

Where a supplier cannot fulfil the complete quantity, Cargo AI may investigate partial sourcing.

The system must verify:

- Quantity available from each supplier.
- Qualification of each supplier.
- SKU applicability.
- Delivery timelines.
- Handling requirements.
- Procurement restrictions.

A split sourcing proposal requires authorised procurement review.

## 11. Lead-Time Assessment

Lead time must be assessed against the actual operational requirement.

Relevant information includes:

- Supplier lead time.
- Order date.
- Expected delivery date.
- Required receiving date.
- Hub location.
- Transportation requirements.
- Production or customer delivery deadline.

### 11.1 Estimated Arrival

Estimated Arrival Date = Order Date + Supplier Lead Time

This is a planning estimate, not a confirmed delivery commitment.

Cargo AI should identify whether the supplier's estimated delivery date can meet the required date.

### 11.2 Lead-Time Risk

A technically compatible product may still be unsuitable if it cannot arrive before the operational requirement.

The system should identify:

- Late-arrival risk.
- Unconfirmed delivery dates.
- Transportation uncertainty.
- Additional handling time.
- Potential production impact.

## 12. Minimum Order Quantity (MOQ)

Minimum Order Quantity represents the smallest quantity a supplier may accept for an order.

Cargo AI should verify MOQ before preparing a sourcing recommendation.

### 12.1 MOQ Validation

Compare:

Required Quantity versus Supplier MOQ

If the required quantity is below the supplier MOQ, the system should identify the potential excess quantity or procurement restriction.

If MOQ is unavailable, the system must report it as unknown.

### 12.2 Excess Procurement

An MOQ higher than the required quantity may create:

- Excess inventory.
- Additional storage requirements.
- Working-capital impact.
- Obsolescence risk.
- Additional handling costs.

Cargo AI may estimate these impacts only when sufficient data exists.

It must not approve excess procurement.

## 13. Cost and Budget Assessment

Alternative sourcing and substitution may create additional costs.

Relevant cost elements include:

- Unit purchase cost.
- Additional quantity due to MOQ.
- Transportation cost.
- Special handling charges.
- Inspection costs.
- Storage costs.
- Potential expedite charges.
- Other verified procurement expenses.

### 13.1 Estimated Purchase Cost

Estimated Purchase Cost = Required Order Quantity × Verified Unit Cost

Where MOQ applies, the procurement quantity used for the estimate must reflect the applicable supplier requirement.

### 13.2 Incremental Cost

Incremental Cost = Alternative Sourcing Cost − Original Sourcing Cost

This calculation should only compare costs on a consistent basis and with sufficiently reliable source information.

### 13.3 Budget Validation

Cargo AI should check:

- Allocated budget.
- Actual expenditure.
- Committed costs.
- Available budget.
- Estimated additional sourcing cost.

If the alternative exceeds available budget, the system must flag the shortfall.

It must not approve additional spending or bypass financial controls.

## 14. Inventory and Stock-Out Impact

Before proposing an alternative, Cargo AI should establish the operational need.

Relevant information includes:

- Hub-level on-hand quantity.
- Reserved quantity.
- Available quantity.
- Incoming purchase orders.
- Expected replenishment dates.
- Required quantity.
- Customer order commitments.
- Production requirements, where available.

Available Inventory = On-hand Quantity − Reserved Quantity

Where demand information is available:

Stock Cover = Available Inventory / Average Daily Demand

The system should identify whether exact SKU sourcing or an authorised substitute could reduce the stock-out risk.

However, it must not treat an unapproved substitute as usable inventory.

## 15. Alternative Evaluation Framework

Cargo AI should compare the following dimensions before preparing a recommendation.

| Evaluation factor | Required validation |
|---|---|
| Original SKU | Exact requested product identified |
| Alternative SKU | Formally documented compatibility |
| Compatibility approval | Authorised evidence available |
| Product specifications | Relevant requirements reviewed |
| Handling | Product-specific conditions verified |
| Supplier qualification | Approved status and validity |
| Site applicability | Required hub or site verified |
| Capacity | Sufficient available quantity |
| Lead time | Delivery within required timeframe |
| MOQ | Minimum quantity understood |
| Cost | Verified cost information |
| Budget | Available budget assessed |
| Procurement approval | Authorised decision required |

A candidate that fails a mandatory compatibility or qualification check must not be presented as an approved substitution.

## 16. Alternative Sourcing Investigation Workflow

Cargo AI should follow this process:

**Step 1 – Identify the original requirement**

Retrieve the original SKU, quantity, destination hub and required delivery date.

**Step 2 – Check inventory**

Review on-hand, reserved and available quantities.

**Step 3 – Identify the sourcing problem**

Determine whether the original supplier is delayed, unavailable or unable to meet the quantity.

**Step 4 – Search for exact SKU alternatives**

Identify qualified suppliers capable of providing the exact original SKU.

**Step 5 – Validate supplier qualification**

Check approval status and validity.

**Step 6 – Check site applicability**

Verify that the supplier is eligible for the required hub.

**Step 7 – Evaluate supplier capacity**

Check whether sufficient quantity can be supplied.

**Step 8 – Assess lead time and MOQ**

Compare supplier delivery capability and minimum quantity requirements.

**Step 9 – Investigate compatible SKUs**

Only consider alternatives with documented compatibility relationships.

**Step 10 – Compare specifications and handling**

Identify differences and missing technical information.

**Step 11 – Evaluate cost and budget**

Estimate procurement and transportation costs.

**Step 12 – Prepare comparison**

Present exact SKU options separately from proposed substitution options.

**Step 13 – Escalate for approval**

Submit substitution candidates to authorised engineering and procurement personnel.

**Step 14 – Record the authorised decision**

Preserve the approved SKU, approval evidence, responsible authority and decision status.

## 17. Example Investigation

Consider a hypothetical automotive component shortage at Hub S – Chennai.

The required SKU is unavailable in sufficient quantity, and the existing supplier cannot meet the required delivery date.

Cargo AI should:

1. Identify the original SKU.
2. Check available inventory.
3. Calculate the quantity shortfall.
4. Review incoming purchase orders.
5. Search for alternative suppliers of the exact SKU.
6. Validate supplier qualification.
7. Review supplier capacity and lead time.
8. Check MOQ and estimated cost.
9. If exact SKU sourcing is insufficient, retrieve documented compatible SKU references.
10. Compare available product specifications.
11. Verify product-handling requirements.
12. Identify missing compatibility evidence.
13. Prepare a comparison of exact SKU sourcing and potential substitutions.
14. Escalate substitution candidates to authorised engineering and procurement personnel.

If a candidate SKU appears similar but lacks formal compatibility approval, Cargo AI must mark it as unverified and must not recommend it as an approved substitute.

## 18. Relevant Cargo AI Data Sources

| Dataset | Application |
|---|---|
| SKU Master | Original SKU, category and recorded compatibility references |
| Supplier Records | Supplier qualification, supported SKUs, lead time and capacity |
| Inventory Records | Available stock by hub |
| Purchase Orders | Existing sourcing commitments and expected deliveries |
| Shipment Master | Related shipment and transportation information |
| Customer Orders & SLA | Customer commitments and priority |
| Freight Rate Records | Transportation cost references |
| Logistics Budgets | Available budget and committed expenditure |
| Knowledge Base Index | Supplier, procurement and product-handling guidance |

The dataset may contain SKU compatibility references without containing full engineering approval documentation.

Cargo AI must distinguish a recorded compatibility reference from a formally authorised substitution decision.

## 19. Agent Responsibilities and Restrictions

### Shipment Investigation Agent

May:

- Identify delays affecting the original SKU.
- Investigate supplier-related shipment problems.
- Review expected shipment arrivals.

### Risk Assessment Agent

May:

- Identify stock-out and production risks.
- Assess customer impact.
- Prioritise shortages based on operational urgency.

### Inventory & Sourcing Agent

May:

- Identify exact SKU sourcing options.
- Retrieve recorded compatible SKU references.
- Validate supplier qualification.
- Assess capacity, lead time and MOQ.
- Compare inventory and sourcing alternatives.

It must not independently approve product substitutions.

### Mitigation Planning Agent

May:

- Compare sourcing alternatives with other mitigation options.
- Estimate incremental cost.
- Assess budget constraints.
- Prepare approval-ready recommendations.

### Prohibited Actions

No agent may:

- Infer compatibility from similar product names.
- Invent product specifications.
- Create unverified SKU compatibility relationships.
- Treat a Conditional supplier as fully approved.
- Assume supplier capacity is available.
- Ignore MOQ restrictions.
- Approve engineering changes.
- Approve product substitutions.
- Create or approve purchase orders.
- Commit expenditure.
- Bypass quality, engineering or procurement controls.

## 20. Escalation Conditions

Escalation is required when:

- Exact SKU sourcing is unavailable.
- A compatible SKU lacks formal approval.
- Product specifications conflict.
- Required product specifications are missing.
- Handling requirements are unknown.
- Supplier qualification is Conditional or unverified.
- Supplier capacity is insufficient or unknown.
- Lead time cannot meet the required date.
- MOQ creates excess procurement.
- Cost exceeds available budget.
- Product substitution requires engineering approval.
- Procurement approval is pending.

The escalation should include:

- Original SKU.
- Proposed alternative SKU.
- Required quantity.
- Receiving hub.
- Required delivery date.
- Inventory position.
- Compatibility evidence.
- Specification differences.
- Handling constraints.
- Supplier qualification.
- Capacity and lead-time assessment.
- MOQ.
- Estimated cost.
- Outstanding approvals.

## 21. Key Decision Principles

1. Confirm the exact SKU or formally approved compatible SKU.
2. Verify supplier qualification, capacity, lead time and MOQ.
3. Check product specifications and handling constraints.
4. Do not infer compatibility from similar product names.
5. Distinguish exact SKU sourcing from product substitution.
6. Do not treat a dataset compatibility reference as automatic approval.
7. Preserve missing information and unresolved technical differences.
8. Require authorised engineering and procurement approval for substitutions.
9. Do not create purchase commitments or approve spending.
10. Prefer evidence-based sourcing recommendations over unsupported assumptions.

## 22. Document Limitations

This document provides synthetic classroom guidance for alternative sourcing and product substitution.

It does not establish actual engineering equivalence, product certification, approved substitution lists, supplier contracts or procurement authority limits.

All product substitutions must be supported by applicable technical documentation and approved by authorised engineering, quality and procurement personnel.

**End of Document – Alternative Sourcing and Substitution Policy**