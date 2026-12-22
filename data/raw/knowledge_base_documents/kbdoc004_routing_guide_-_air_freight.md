# Routing Guide – Air Freight

**Document ID:** KBDOC004  
**Version:** 1.0  
**Document Type:** Routing Guide  
**Transport Mode:** Air Freight  
**Source:** Synthetic Classroom Material  
**Project:** Cargo AI – Agentic Supply Chain Risk Intelligence and Decision Support System

---

## 1. Purpose

This document establishes a structured framework for evaluating air-freight transportation as a potential mitigation option for delayed, urgent or business-critical shipments.

It guides Cargo AI in comparing air freight against existing transportation arrangements by considering urgency, delivery commitments, transportation cost, available capacity, airport connectivity, carrier capability and cargo-handling requirements.

Air freight may reduce transportation time in suitable circumstances, but it can also introduce significantly higher transportation costs and additional handling or compliance requirements.

This document provides synthetic classroom guidance. It is not a live airline schedule, air cargo quotation or authorised booking instruction.

## 2. Scope

This guide applies to:

- Urgent shipment recovery.
- High-priority customer orders.
- Production-critical components.
- Emergency inventory replenishment.
- Domestic and international air-freight evaluation.
- Air cargo capacity assessment.
- Airport-related disruptions.
- Alternative transportation planning.
- Budget-constrained mitigation decisions.

It supports Cargo AI's three operational hubs:

- **Hub W – Mumbai Gateway:** Imported electronic components and machinery parts.
- **Hub S – Chennai:** Automotive components, export consignments and production support.
- **Hub N – Delhi NCR:** Regional distribution, consumer goods and temperature-sensitive products.

Actual airport connectivity and available air routes must be verified. A hub's location does not automatically establish an approved airport pair.

## 3. When to Consider Air Freight

Air freight should be considered as a candidate mitigation when the potential business benefit justifies its additional cost and operational requirements.

Possible situations include:

- A shipment is likely to miss a critical production deadline.
- A high-priority customer order is at risk.
- Existing transportation delays threaten an important delivery commitment.
- Inventory levels are insufficient to support upcoming demand.
- An urgent replacement shipment is required.
- Other transportation alternatives cannot meet the required delivery window.

Air freight should not be selected merely because it is generally faster than sea or road transportation.

Cargo AI must compare urgency, cost, capacity, feasibility and compliance before presenting an air-freight recommendation.

## 4. Airport Pair Validation

An air-freight movement normally involves an origin airport and a destination airport.

Cargo AI should validate:

- Origin airport.
- Destination airport.
- Airport pair.
- Shipment origin and final destination.
- Applicable transportation lane.
- Available connecting airports, if applicable.
- Ground transportation requirements.
- Airport handling arrangements.
- Relevant delivery hub.

Where a shipment requires multiple transportation stages, the system should identify the complete movement rather than treating the airport-to-airport journey as the entire delivery process.

For example, a shipment may require:

1. Collection from the origin hub.
2. Ground transportation to the origin airport.
3. Airport cargo acceptance.
4. Air transportation.
5. Arrival and cargo handling at the destination airport.
6. Customs processing, where applicable.
7. Ground transportation to the destination hub.
8. Final receiving and delivery confirmation.

The estimated end-to-end delivery duration must account for relevant stages where supporting information is available.

## 5. Carrier Capability Validation

Before evaluating air freight, Cargo AI must verify that the proposed carrier supports air transportation.

The system should check:

- Carrier identity.
- Supported transport modes.
- Applicable airport pair.
- Cargo acceptance capability.
- Service availability evidence.
- Applicable rate records.
- Carrier and lane compatibility.
- Relevant contractual or routing restrictions.

A carrier listed in the dataset must not automatically be considered suitable for every shipment.

If the carrier does not support air transportation according to the available carrier records, the system must flag the mismatch.

Unverified carrier capability must be reported as unknown rather than assumed.

## 6. Cargo Restrictions and Handling Requirements

Not every product is suitable for unrestricted air transportation.

Cargo AI must examine product characteristics and applicable transportation restrictions.

Important considerations include:

- Product category.
- Shipment weight and dimensions.
- Fragile or sensitive components.
- Temperature-control requirements.
- Packaging requirements.
- Restricted or regulated cargo.
- Documentation requirements.
- Handling and storage arrangements.

### 6.1 Standard Cargo

For standard cargo, verify:

- Packaging suitability.
- Weight and dimensions.
- Cargo acceptance requirements.
- Loading and handling arrangements.

### 6.2 Fragile Cargo

For fragile products, consider:

- Protective packaging.
- Handling procedures.
- Shock and vibration exposure.
- Appropriate cargo handling facilities.
- Loading and unloading requirements.

### 6.3 Temperature-Sensitive Cargo

For temperature-sensitive products, verify:

- Product-specific temperature requirements.
- Suitable temperature-controlled handling.
- Storage arrangements at airports.
- Temperature monitoring.
- Transit exposure.
- Evidence of temperature compliance.

A temperature excursion must be escalated to qualified personnel.

Cargo AI must not independently declare temperature-sensitive goods safe or unsafe.

### 6.4 Restricted or Regulated Cargo

Some products may be subject to airline, aviation, customs or other regulatory restrictions.

The system must check applicable documentation and cargo acceptance requirements using authoritative and current information.

If the restrictions cannot be verified, the system must not recommend the shipment as ready for air transportation.

## 7. Transit-Time Assessment

Air freight may offer shorter flight duration than other transportation modes, but end-to-end delivery time includes additional activities.

Relevant stages include:

- Pickup and origin handling.
- Cargo acceptance.
- Security screening.
- Export documentation and clearance, where applicable.
- Waiting for departure.
- Flight duration.
- Connecting flight time.
- Arrival handling.
- Customs clearance, where applicable.
- Destination airport release.
- Final ground transportation.

Cargo AI should distinguish:

**Flight duration:** Time spent travelling by air.

**Airport processing time:** Time spent in airport-related handling and processing.

**End-to-end transit duration:** Time from the relevant shipment departure point to the final delivery point.

Where reliable timestamps are available:

Actual Transit Duration = Actual Arrival Time − Actual Departure Time

The calculation must use consistent timestamps and time zones.

An estimated flight duration must not be presented as a guaranteed delivery time.

## 8. Air Freight Capacity Assessment

Air freight feasibility depends on the availability of suitable cargo capacity.

Cargo AI should investigate:

- Available carrier capacity.
- Shipment weight.
- Shipment volume.
- Cargo dimensions.
- Applicable weight restrictions.
- Cargo acceptance conditions.
- Required handling facilities.
- Departure schedule.
- Connecting-flight requirements.

Where capacity information is missing, the system must report capacity availability as unknown.

Historical freight-rate records do not prove that current airline capacity is available.

A possible air route must not be represented as a confirmed booking or reserved allocation.

## 9. Air Freight Cost Assessment

Air freight may introduce additional costs compared with existing sea or road transportation arrangements.

Potential cost components include:

- Air transportation charges.
- Origin handling charges.
- Destination handling charges.
- Security screening charges.
- Documentation charges.
- Customs-related expenses, where applicable.
- Ground transportation.
- Special cargo handling.
- Temperature-controlled handling.
- Other verified service charges.

The actual cost components depend on the applicable carrier quotation and commercial terms.

Cargo AI must distinguish documented costs from estimated or unknown expenses.

### 9.1 Incremental Cost Calculation

Air freight should be compared with the relevant existing transportation option.

Incremental Cost = Estimated Air Freight Cost − Baseline Transportation Cost

For a positive incremental cost, the additional expenditure is higher than the baseline.

For a negative incremental cost, the estimated air-freight cost is lower than the baseline, although this result must be verified against the underlying rates and scope.

The comparison must use:

- The same shipment or comparable cargo quantity.
- Consistent currency.
- Comparable origin and destination.
- Relevant service scope.
- Valid rate periods.
- Applicable additional charges.

### 9.2 Total Mitigation Cost

Where additional costs are documented, Cargo AI may calculate:

Total Mitigation Cost = Air Freight Cost + Additional Handling Cost + Ground Transportation Cost + Other Applicable Charges

Avoid double-counting charges already included in a quoted rate.

## 10. Budget Assessment

Air freight must be evaluated against the available logistics budget.

Cargo AI should retrieve the relevant hub and planning-period budget information.

The budget dataset contains:

- Allocated budget.
- Actual expenditure.
- Committed costs.
- Available budget.

The available budget is calculated as:

Available Budget = Allocated Budget − Actual Expenditure − Committed Costs

The system should compare the estimated incremental mitigation cost with the available budget.

Budget Utilisation (%) = (Estimated Mitigation Cost / Available Budget) × 100

This calculation is meaningful only when available budget is positive and the mitigation cost and budget use consistent currency and accounting scope.

The system should classify the result as:

- Within available budget.
- Exceeds available budget.
- Budget information unavailable.
- Budget calculation not possible.

A recommendation within the available budget is not automatically authorised expenditure.

## 11. Comparison With Existing Transportation

Air freight should be evaluated alongside the existing transportation arrangement.

| Evaluation factor | Air freight assessment |
|---|---|
| Urgency | Can it meet the required delivery window? |
| Transit time | What is the estimated end-to-end duration? |
| Cost | What is the total estimated cost? |
| Incremental cost | What additional expenditure is required? |
| Capacity | Is suitable capacity verified? |
| Carrier | Does the carrier support the required service? |
| Airport pair | Is the route validated? |
| Cargo restrictions | Can the cargo be accepted and handled? |
| Budget | Is sufficient budget available? |
| Compliance | Are applicable requirements satisfied? |
| Business impact | Does it reduce production or customer-service risk? |

A faster transportation option is not automatically the best mitigation.

The final comparison must consider the financial impact and operational feasibility alongside the expected time benefit.

## 12. Customer and Production Impact

Air-freight evaluation should be connected to actual business requirements.

Cargo AI should examine:

- Affected customer orders.
- Customer priority.
- Committed delivery dates.
- Production requirements.
- Available inventory.
- Stock cover.
- Alternative sourcing options.
- Potential SLA exposure.
- Consequences of further delay.

For example, air freight may be more valuable for a small quantity of production-critical components than for a large shipment with sufficient inventory cover.

However, the system must not assume that a shipment is production-critical without supporting order, inventory or business evidence.

## 13. Air-Freight Mitigation Workflow

Cargo AI should follow this workflow when evaluating air freight.

**Step 1 – Identify the shipment**

Retrieve shipment identity, origin, destination, carrier, mode and current status.

**Step 2 – Determine urgency**

Review customer orders, committed delivery windows, production impact and inventory availability.

**Step 3 – Validate the airport pair**

Identify suitable origin and destination airports using verified route information.

**Step 4 – Validate carrier capability**

Confirm that the proposed carrier supports air transportation and the relevant service.

**Step 5 – Check cargo restrictions**

Review product type, packaging, dimensions, handling requirements and regulatory restrictions.

**Step 6 – Investigate capacity**

Check whether appropriate capacity is confirmed. Treat missing information as unknown.

**Step 7 – Estimate end-to-end transit time**

Include airport handling, processing, flight and final delivery stages where evidence is available.

**Step 8 – Calculate transportation cost**

Estimate air-freight charges and additional handling expenses using applicable rate information.

**Step 9 – Calculate incremental cost**

Compare the air-freight option with the baseline transportation cost.

**Step 10 – Check available budget**

Evaluate the incremental cost against the relevant hub budget.

**Step 11 – Compare mitigation alternatives**

Assess air freight against existing transportation, approved sourcing alternatives and inventory-based options.

**Step 12 – Present recommendation**

Provide supporting evidence, assumptions, unknowns, expected benefits and financial impact.

**Step 13 – Human approval**

Submit the recommendation to an authorised logistics or finance decision-maker.

No booking or capacity commitment may occur automatically.

## 14. Example Investigation

Consider a hypothetical shipment of electronic components destined for an assembly operation.

The shipment is delayed, and the delay may affect a production requirement.

Cargo AI should:

1. Identify the affected shipment and customer orders.
2. Determine the expected production impact.
3. Review available inventory and stock cover.
4. Check the current transportation status.
5. Identify whether air freight is a possible alternative.
6. Validate the origin and destination airport pair.
7. Verify carrier capability.
8. Check cargo handling and acceptance requirements.
9. Investigate whether suitable air cargo capacity is confirmed.
10. Estimate the end-to-end delivery time.
11. Calculate air-freight cost and incremental cost.
12. Compare the incremental cost against the available budget.
13. Compare air freight with other mitigation options.
14. Present the recommendation for human approval.

If the airport pair, carrier capability, capacity or cargo restrictions cannot be verified, the system must clearly identify those limitations.

It must not state that the shipment can be moved by air until the relevant operational requirements are confirmed.

## 15. Relevant Cargo AI Data Sources

| Dataset | Application |
|---|---|
| Shipment Master | Shipment origin, destination, carrier and transport mode |
| Tracking Events | Shipment movement and delivery observations |
| Carrier Records | Carrier identity and supported transportation modes |
| Lane/Port Records | Lane and route reference information |
| Disruption & Weather Events | Relevant disruption evidence |
| Customer Orders & SLA | Delivery commitments and business impact |
| SKU Master | Product category and handling requirements |
| Inventory Records | Stock availability and replenishment requirements |
| Freight Rate & Cost Records | Air-freight rate and cost comparison |
| Logistics Budgets | Available budget and expenditure assessment |
| Customs Compliance Records | Customs-related shipment status |
| Knowledge Base Index | Relevant operational and handling guidance |

The available synthetic datasets do not necessarily contain live airport schedules, real-time cargo capacity, current airline quotations or confirmed bookings.

These values must be obtained from an authorised and verified source before being treated as confirmed.

## 16. Agent Responsibilities and Restrictions

### Shipment Investigation Agent

May:

- Retrieve shipment details.
- Analyse tracking events.
- Identify shipment delays.
- Validate carrier and transportation mode.
- Identify missing airport or route information.

### Risk Assessment Agent

May:

- Assess urgency.
- Identify affected customer orders.
- Evaluate production and stock-out exposure.
- Prioritise business-critical shipments.

### Inventory & Sourcing Agent

May:

- Check inventory availability.
- Assess stock cover.
- Identify approved sourcing alternatives.
- Evaluate whether inventory or sourcing can reduce the need for air freight.

### Mitigation Planning Agent

May:

- Compare air, sea and road transportation options.
- Calculate incremental costs.
- Evaluate budget constraints.
- Compare transit-time and business-impact trade-offs.
- Prepare recommendations for approval.

### Prohibited Actions

No agent may:

- Book air cargo automatically.
- Reserve or commit airline capacity.
- Confirm an unverified flight schedule.
- Assume that cargo will be accepted by an airline.
- Ignore cargo restrictions.
- Approve expenditure.
- Change a shipment's transportation mode without approval.
- Present estimated costs as confirmed quotations.
- Bypass customs, aviation or product-handling requirements.

## 17. Escalation Conditions

Human escalation is required when:

- Air freight is proposed for a high-impact shipment.
- The required airport pair cannot be verified.
- Carrier capability is uncertain.
- Cargo restrictions are unclear.
- Temperature-controlled handling cannot be confirmed.
- Air cargo capacity is unavailable or unverified.
- The estimated cost exceeds the available budget.
- The proposed mitigation requires additional financial approval.
- Customs or other regulatory requirements remain unresolved.
- A transportation-mode change is proposed.

The escalation record should contain:

- Shipment ID.
- Affected customer orders.
- Business urgency.
- Existing transportation arrangement.
- Proposed airport pair.
- Proposed carrier.
- Cargo-handling requirements.
- Capacity verification status.
- Estimated end-to-end transit time.
- Baseline transportation cost.
- Estimated air-freight cost.
- Incremental cost.
- Available budget.
- Supporting evidence.
- Unresolved risks.
- Required approval.

## 18. Key Decision Principles

1. Consider air freight only after comparing urgency, cost and capacity.
2. Validate the airport pair and carrier capability.
3. Verify cargo restrictions and handling requirements.
4. Evaluate end-to-end delivery time rather than flight duration alone.
5. Calculate incremental cost against the baseline transportation option.
6. Check the relevant hub's available budget.
7. Consider inventory and production impact before recommending expedited transportation.
8. Treat unverified capacity and route availability as unknown.
9. Distinguish estimated rates from confirmed commercial quotations.
10. Require human approval before booking or committing capacity.

## 19. Document Limitations

This document provides synthetic classroom guidance for air-freight evaluation.

It does not establish live airport connectivity, airline schedules, available cargo capacity, confirmed freight quotations, cargo acceptance or authorised booking instructions.

All operational recommendations must be based on verified and current information from relevant carriers, airport operators, logistics teams, finance teams and regulatory authorities.

**End of Document – Routing Guide: Air Freight**