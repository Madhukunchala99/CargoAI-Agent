# Inventory and Safety Stock Policy

**Document ID:** KBDOC013  
**Version:** 1.0  
**Document Type:** Inventory Policy  
**Source:** Synthetic Classroom Material  
**Project:** Cargo AI – Agentic Supply Chain Disruption and Shipment Risk Intelligence System

---

## 1. Purpose

This document establishes the procedure for analysing inventory availability, safety stock, daily consumption and stock-out risk across the Cargo AI supply chain.

It guides Cargo AI in determining available inventory, identifying stock shortages, estimating days of cover, reviewing incoming replenishment and evaluating possible inventory transfers between hubs.

The objective is to provide reliable inventory visibility and support operational decisions without assuming that recorded stock is automatically available for use or transfer.

This document is synthetic classroom guidance. It does not establish actual company-specific safety-stock levels, replenishment rules or inventory transfer authority.

## 2. Scope

This policy applies to inventory analysis across the three Cargo AI hubs:

- **Hub W – Mumbai Gateway:** Imported electronic components and machinery parts.
- **Hub S – Chennai:** Automotive components and production support.
- **Hub N – Delhi NCR:** Consumer goods and temperature-sensitive products.

It applies when:

- Inventory availability must be checked.
- A stock-out risk is suspected.
- An incoming purchase order is delayed.
- Production or customer demand may exceed available stock.
- Safety-stock requirements may be breached.
- Inventory transfers between hubs are being considered.
- Alternative sourcing or replenishment is required.
- Management requires a hub-level inventory risk report.

## 3. Inventory Terminology

### 3.1 On-Hand Quantity

On-hand quantity represents the quantity recorded as physically held in the inventory system.

It does not automatically establish that all recorded units are usable, quality-released or available for allocation.

### 3.2 Reserved Quantity

Reserved quantity represents inventory already allocated or committed to existing requirements.

Reserved stock must not be treated as freely available for another order without an authorised allocation change.

### 3.3 Available Quantity

Available quantity represents the stock remaining after reserved quantities are deducted from on-hand quantities.

### 3.4 Safety Stock

Safety stock is an additional inventory buffer maintained to reduce the risk of shortages caused by demand variation, supply delays or other uncertainties.

The applicable safety-stock level must come from an authorised planning policy or validated inventory record.

### 3.5 Daily Consumption

Daily consumption represents the quantity of inventory used or demanded per day over a defined measurement period.

The calculation must use reliable and relevant consumption data.

### 3.6 Days of Cover

Days of cover estimates how long available inventory can support consumption at the validated daily rate.

It is a planning indicator, not a guaranteed stock-out date.

## 4. Inventory Identification and Hub Validation

Before analysing inventory, Cargo AI must identify the correct SKU and destination hub.

Relevant fields include:

- Inventory record ID.
- SKU ID.
- Hub ID.
- On-hand quantity.
- Reserved quantity.
- Available quantity.
- Safety-stock quantity, where available.
- Inventory timestamp.
- Storage location, where available.
- Product handling requirements.

### 4.1 Hub Identification

Cargo AI must distinguish between:

- HUB_W – Mumbai Gateway.
- HUB_S – Chennai.
- HUB_N – Delhi NCR.

Inventory at one hub must not automatically be treated as available at another hub.

### 4.2 SKU Validation

The system should verify that the inventory record references the required SKU.

A similar product description or category is not sufficient to establish SKU equivalence.

### 4.3 Duplicate Inventory Records

If multiple records exist for the same SKU and hub, Cargo AI should understand whether they represent separate storage locations, batches or duplicate records.

It must not automatically add quantities without checking the record structure and aggregation rules.

## 5. Available Inventory Calculation

Available inventory must be calculated using the on-hand and reserved quantities.

**Available Quantity = On-hand Quantity − Reserved Quantity**

### Example

Consider a hypothetical inventory record:

- On-hand quantity: 1,000 units.
- Reserved quantity: 250 units.

Available quantity:

1,000 − 250 = 750 units.

The available quantity is 750 units.

Cargo AI should compare its calculated result with the recorded available quantity.

If the values disagree, the system must flag the discrepancy and avoid silently selecting one value.

### 5.1 Negative or Invalid Quantities

The system should identify:

- Negative on-hand quantity.
- Negative reserved quantity.
- Reserved quantity greater than on-hand quantity.
- Missing quantity fields.
- Inconsistent available quantity.
- Invalid SKU or hub references.

Such records require investigation before they are used in a sourcing or fulfilment recommendation.

## 6. Inventory Timestamp and Data Freshness

Inventory information may become outdated as goods are received, allocated, transferred or consumed.

Cargo AI must check the inventory timestamp before using the record.

Relevant checks include:

- Inventory observation timestamp.
- Timezone.
- Data source.
- Last update.
- Record status.
- Age of the observation.
- Consistency with recent purchase orders or shipment receipts.

### 6.1 Stale Inventory

If an inventory record is older than the applicable freshness requirement, the system should flag it as potentially stale.

This document does not establish a universal freshness threshold.

The applicable threshold must come from an authorised operational policy or configured system requirement.

### 6.2 Missing Timestamp

If the timestamp is missing, Cargo AI must identify the inventory record as having unverified freshness.

It must not assume that the recorded quantity represents current stock.

### 6.3 Conflicting Inventory Evidence

If inventory records conflict with purchase order receipts, transfer records or other operational evidence, Cargo AI should preserve the conflicting values and escalate the discrepancy.

## 7. Safety Stock Assessment

Safety stock helps protect operations against uncertainty in demand and supply.

Cargo AI should compare available inventory with the applicable safety-stock level.

### 7.1 Safety-Stock Comparison

Inventory Position = Available Quantity − Safety Stock

Possible interpretations:

- Positive result: available stock is above safety stock.
- Zero result: available stock is exactly at safety stock.
- Negative result: available stock is below safety stock.

### 7.2 Example

Consider:

- Available quantity: 750 units.
- Safety stock: 500 units.

Inventory position:

750 − 500 = 250 units above safety stock.

If available quantity is 300 units:

300 − 500 = −200 units.

The inventory is 200 units below the specified safety-stock level.

### 7.3 Missing Safety Stock

If the safety-stock value is unavailable, Cargo AI must not invent one.

It may still report available inventory and days of cover if sufficient data exists, but it must identify that safety-stock risk cannot be evaluated reliably.

## 8. Daily Consumption Validation

Days-of-cover calculations depend on accurate daily consumption information.

Cargo AI should retrieve consumption data from an authorised and relevant source.

Relevant information may include:

- SKU ID.
- Hub ID.
- Consumption quantity.
- Measurement period.
- Observation dates.
- Unit of measurement.
- Demand category.
- Source system.
- Data completeness.

### 8.1 Average Daily Consumption

Where validated consumption data exists:

Average Daily Consumption = Total Consumption During Period / Number of Valid Days

The calculation should use a clearly defined observation period.

### Example

If a product has recorded consumption of 3,000 units over 30 valid days:

3,000 / 30 = 100 units per day.

The average daily consumption is 100 units.

### 8.2 Consumption Data Quality

Before using consumption data, Cargo AI should check:

- Missing observations.
- Duplicate records.
- Invalid quantities.
- Incorrect measurement units.
- Incomplete observation periods.
- Unusual demand spikes.
- Seasonal or exceptional demand.
- Whether the data belongs to the correct SKU and hub.

### 8.3 Zero or Missing Consumption

If average daily consumption is zero, days of cover must not be calculated by dividing by zero.

If consumption data is missing or unreliable, the system must report that days of cover cannot be reliably estimated.

It must not invent a consumption rate.

## 9. Days-of-Cover Calculation

Days of cover estimates how long the available stock may support consumption.

**Days of Cover = Available Quantity / Validated Average Daily Consumption**

### Example

Consider:

- Available quantity: 750 units.
- Average daily consumption: 100 units.

Days of cover:

750 / 100 = 7.5 days.

The available stock represents approximately 7.5 days of cover at the observed consumption rate.

### 9.1 Interpretation

Cargo AI may use days of cover to identify:

- Inventory with sufficient coverage.
- Inventory approaching safety-stock levels.
- Inventory at elevated stock-out risk.
- Inventory requiring replenishment investigation.

The interpretation must also consider incoming supply, demand variation and operational requirements.

### 9.2 Days of Cover Is Not a Guaranteed Stock-Out Date

Actual inventory depletion may differ because of:

- Demand variation.
- Production changes.
- New reservations.
- Incoming receipts.
- Inventory adjustments.
- Quality holds.
- Transfer activity.

The system must present days of cover as an estimate.

## 10. Safety-Stock Coverage Assessment

Cargo AI should consider both available stock and safety stock when evaluating inventory risk.

Where consumption is validated:

Safety-Stock Coverage Days = Safety Stock / Average Daily Consumption

### Example

- Safety stock: 500 units.
- Average daily consumption: 100 units.

Safety-stock coverage:

500 / 100 = 5 days.

This indicates that the safety-stock quantity represents approximately five days of consumption.

It does not independently establish the correct replenishment date.

### 10.1 Inventory Risk Interpretation

| Inventory condition | Interpretation |
|---|---|
| Available stock above safety stock | Buffer currently exists |
| Available stock equals safety stock | At the specified safety-stock level |
| Available stock below safety stock | Safety-stock breach |
| Available stock equals zero | No available quantity recorded |
| Consumption unavailable | Days of cover cannot be validated |
| Inventory timestamp stale | Current stock position requires verification |

These are analytical indicators, not automatic inventory allocation decisions.

## 11. Incoming Purchase Orders and Replenishment

Inventory analysis should include incoming supply where reliable purchase order information exists.

Relevant fields include:

- PO ID.
- Supplier ID.
- SKU ID.
- Destination hub.
- Ordered quantity.
- Order date.
- Expected delivery date.
- Purchase order status.
- Unit cost.

### 11.1 Purchase Order Validation

Cargo AI should check:

- The purchase order references the correct SKU.
- The supplier exists.
- The destination hub is correct.
- The order status is valid.
- The expected delivery date is available.
- The incoming quantity is relevant to the inventory requirement.

### 11.2 Incoming Quantity

An open or in-transit purchase order must not automatically be treated as received inventory.

The system should distinguish between:

- Confirmed received stock.
- Partially received stock.
- In-transit supply.
- Open purchase orders.
- Unconfirmed replenishment.

### 11.3 Replenishment Timing

Cargo AI should compare expected replenishment dates with estimated inventory depletion.

If incoming stock is expected after the estimated stock-out period, the system should flag potential replenishment risk.

The estimate must account for the reliability of both inventory and delivery information.

## 12. Inventory Risk Classification

Cargo AI may classify inventory risk using validated information.

Relevant factors include:

- Available quantity.
- Safety-stock quantity.
- Average daily consumption.
- Days of cover.
- Incoming purchase orders.
- Supplier lead time.
- Demand priority.
- Customer commitments.
- Production dependency.
- Inventory timestamp.

### 12.1 Risk Categories

**Sufficient Buffer**

Available inventory is above the applicable safety-stock level, with no identified immediate shortage.

**Safety-Stock Breach**

Available inventory is below the applicable safety-stock level.

**Potential Stock-Out**

Validated consumption and available inventory indicate that stock may be depleted before expected replenishment.

**Critical Shortage**

Available stock is insufficient for a confirmed high-priority requirement or other verified operational need.

**Insufficient Evidence**

The system cannot reliably determine inventory risk because essential information is missing or conflicting.

### 12.2 Classification Limitations

Cargo AI must not use arbitrary numerical risk thresholds unless they are defined by an authorised policy or explicitly configured evaluation rules.

## 13. Inventory Transfer Between Hubs

Inventory transfer may be considered when one hub has surplus stock and another hub faces a shortage.

However, inventory availability at a source hub does not establish that the stock can be transferred.

Cargo AI must evaluate:

- Source hub.
- Destination hub.
- Exact SKU.
- Available quantity at source.
- Reserved quantity.
- Safety-stock requirement at source.
- Required quantity at destination.
- Product handling requirements.
- Transportation feasibility.
- Transfer lead time.
- Vehicle or handling capacity.
- Transfer cost.
- Required approvals.

### 13.1 Source Hub Protection

The system should assess whether transferring inventory would reduce the source hub below its safety-stock requirement.

A transfer that solves one hub's shortage may create another hub's shortage.

### 13.2 Destination Hub Suitability

The receiving hub must be capable of storing and handling the product.

This is especially important for:

- Temperature-sensitive products.
- Fragile goods.
- Special handling requirements.
- Restricted or controlled materials.

### 13.3 Transfer Capacity

The system must verify that transportation and receiving capacity are available.

Historical route information does not prove current transfer capacity.

### 13.4 Transfer Approval

Cargo AI may prepare a transfer recommendation, but it must not:

- Reserve inventory.
- Change stock allocations.
- Create a transfer order.
- Dispatch goods.
- Confirm a transfer.
- Approve transfer expenditure.

All such actions require authorised human approval.

## 14. Inventory Allocation and Reservation Constraints

Available inventory may still be subject to operational restrictions.

Before recommending allocation, Cargo AI should identify:

- Existing reservations.
- Customer commitments.
- Production allocations.
- Quality holds.
- Damaged or restricted inventory, where recorded.
- Batch or expiry restrictions, where applicable.
- Product-specific storage requirements.

The current synthetic inventory dataset may not contain all these fields.

Where restrictions are not represented, the system must identify that additional verification is required.

It must not treat every available quantity as automatically eligible for fulfilment.

## 15. Alternative Sourcing and Stock-Out Mitigation

When inventory is insufficient, Cargo AI may investigate supported mitigation options.

Potential options include:

- Replenishment from an existing approved supplier.
- Alternative approved supplier for the exact SKU.
- Formally approved compatible SKU.
- Inventory transfer from another hub.
- Partial fulfilment, where permitted.
- Revised delivery planning.
- Other authorised operational arrangements.

Each option must be checked against:

- SKU applicability.
- Supplier qualification.
- Product compatibility.
- Lead time.
- Quantity availability.
- Handling requirements.
- Cost.
- Budget.
- Required approvals.

The system must not recommend an unapproved supplier or unverified product substitution.

## 16. Inventory Investigation Workflow

Cargo AI should follow this process.

**Step 1 – Identify the inventory requirement**

Retrieve the SKU and destination hub.

**Step 2 – Retrieve inventory records**

Collect on-hand, reserved and available quantities.

**Step 3 – Validate the calculation**

Check that available quantity equals on-hand quantity less reserved quantity.

**Step 4 – Verify inventory freshness**

Review the inventory timestamp and source.

**Step 5 – Validate safety stock**

Retrieve the applicable safety-stock level.

**Step 6 – Review consumption**

Identify a validated daily consumption rate.

**Step 7 – Calculate days of cover**

Calculate days of cover only when consumption data is sufficient.

**Step 8 – Identify inventory risk**

Compare available stock, safety stock and expected demand.

**Step 9 – Review incoming replenishment**

Check relevant purchase orders and expected delivery dates.

**Step 10 – Assess hub-level impact**

Identify customer orders, production requirements and other affected operations.

**Step 11 – Evaluate mitigation options**

Consider replenishment, alternative sourcing and possible inventory transfers.

**Step 12 – Validate transfer feasibility**

Check source and destination hub constraints, handling and capacity.

**Step 13 – Prepare recommendations**

Present calculations, assumptions, constraints and alternatives.

**Step 14 – Request human approval**

Obtain authorisation before allocation, transfer or procurement actions.

**Step 15 – Preserve investigation state**

Record findings, approvals and unresolved risks.

## 17. Example Investigation

Consider a hypothetical stock shortage at Hub N – Delhi NCR.

The hub has the following inventory information:

- On-hand quantity: 1,000 units.
- Reserved quantity: 300 units.
- Safety stock: 500 units.
- Validated average daily consumption: 100 units.

Available quantity:

1,000 − 300 = 700 units.

Days of cover:

700 / 100 = 7 days.

Safety-stock coverage:

500 / 100 = 5 days.

Inventory position:

700 − 500 = 200 units above safety stock.

Cargo AI should then:

1. Verify the inventory timestamp.
2. Confirm the SKU and destination hub.
3. Review incoming purchase orders.
4. Compare expected replenishment dates with the seven-day stock cover.
5. Identify any customer orders requiring the SKU.
6. Evaluate whether an alternative approved supplier is available.
7. Check whether another hub has potentially transferable inventory.
8. Assess whether a transfer would reduce the source hub below its safety-stock requirement.
9. Verify transportation and receiving capacity.
10. Prepare a mitigation recommendation for authorised review.

The calculations above are illustrative. The example does not establish actual stock levels or safety-stock requirements for Cargo AI.

## 18. Relevant Cargo AI Data Sources

| Dataset | Application |
|---|---|
| Inventory Records | On-hand, reserved and available quantity by hub |
| SKU Master | Product identity, category and handling requirements |
| Customer Orders & SLA | Customer demand and delivery commitments |
| Purchase Orders | Incoming replenishment and expected deliveries |
| Supplier Records | Supplier qualification, lead time and capacity |
| Shipment Master | Shipment and transportation information |
| Tracking Events | Shipment movement and arrival observations |
| Freight Rate Records | Transportation and transfer cost references |
| Lane/Port Records | Route reference information |
| Logistics Budgets | Available budget and committed expenditure |
| Knowledge Base Index | Inventory and procurement policies |

The current synthetic inventory dataset contains 450 inventory records across the three hubs.

It includes on-hand, reserved, available quantities and inventory timestamps.

It does not necessarily contain validated daily consumption history or formally approved safety-stock levels for every SKU.

Cargo AI must not fabricate these missing values.

## 19. Agent Responsibilities and Restrictions

### Shipment Investigation Agent

May:

- Investigate incoming shipment delays.
- Review expected replenishment arrivals.
- Identify transportation-related stock-out exposure.

### Risk Assessment Agent

May:

- Assess inventory shortage risk.
- Identify affected customer orders.
- Prioritise production and distribution exposure.
- Evaluate potential stock-out timing.

### Inventory & Sourcing Agent

May:

- Retrieve inventory records.
- Calculate available stock.
- Compare stock with safety stock.
- Calculate validated days of cover.
- Review incoming purchase orders.
- Identify approved sourcing alternatives.
- Evaluate possible inventory transfers.

It must not independently allocate or transfer inventory.

### Mitigation Planning Agent

May:

- Compare replenishment and transfer alternatives.
- Evaluate estimated costs.
- Assess budget and capacity constraints.
- Prepare approval-ready recommendations.

### Prohibited Actions

No agent may:

- Ignore reserved inventory.
- Invent safety-stock values.
- Invent daily consumption.
- Use stale inventory as confirmed current stock.
- Treat incoming purchase orders as received stock.
- Assume stock is transferable.
- Transfer inventory without capacity verification and approval.
- Allocate stock without authorisation.
- Recommend unapproved SKU substitutions.
- Approve additional expenditure.

## 20. Escalation Conditions

Escalation is required when:

- Available quantity is inconsistent with on-hand and reserved quantities.
- Inventory timestamps are stale or missing.
- Safety-stock values are missing or conflicting.
- Consumption data is insufficient.
- Days of cover indicates potential stock-out.
- Incoming replenishment may arrive too late.
- Inventory is subject to a quality or handling restriction.
- A source hub may fall below safety stock after a transfer.
- Transfer capacity is unavailable or unverified.
- The destination hub cannot satisfy handling requirements.
- Inventory allocation or transfer approval is required.
- No suitable approved sourcing option exists.

The escalation should include:

- SKU ID.
- Source and destination hubs.
- On-hand quantity.
- Reserved quantity.
- Available quantity.
- Safety-stock value.
- Validated consumption rate.
- Days of cover.
- Inventory timestamp.
- Incoming purchase orders.
- Expected replenishment dates.
- Customer and production impact.
- Proposed mitigation.
- Capacity and approval requirements.

## 21. Key Decision Principles

1. Calculate available stock as on-hand less reserved quantity.
2. Compare available stock with safety stock and daily consumption.
3. Estimate days of cover using validated consumption data.
4. Check inventory timestamp and destination hub.
5. Distinguish available inventory from incoming replenishment.
6. Do not invent missing safety-stock or consumption values.
7. Assess the impact of a transfer on both source and destination hubs.
8. Verify product handling and transportation feasibility.
9. Do not assume stock is transferable without capacity and approval.
10. Keep inventory allocation and transfer decisions under authorised human control.

## 22. Document Limitations

This document provides synthetic classroom guidance for inventory availability, safety stock and stock-out risk analysis.

It does not establish actual safety-stock policies, demand forecasts, replenishment parameters, inventory ownership or transfer authority.

Actual inventory movements and allocation decisions must follow authorised operational procedures.

**End of Document – Inventory and Safety Stock Policy**