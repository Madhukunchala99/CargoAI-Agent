# Cold-Chain Handling Procedure

**Document ID:** KBDOC008  
**Version:** 1.0  
**Document Type:** Product Handling Procedure  
**Source:** Synthetic Classroom Material  
**Project:** Cargo AI – Agentic Supply Chain Disruption and Shipment Risk Intelligence System

---

## 1. Purpose

This document establishes a structured procedure for monitoring and investigating temperature-sensitive shipments throughout transportation and storage.

It guides Cargo AI in reviewing product-specific temperature requirements, analysing temperature-monitoring evidence, identifying suspected temperature excursions, preserving sensor observations and escalating potential product-quality risks.

The objective is to improve cold-chain visibility and ensure that suspected temperature deviations are investigated by qualified personnel.

This document is synthetic classroom guidance. It is not a product safety determination, quality release instruction or substitute for an authorised product-handling procedure.

## 2. Scope

This procedure applies to temperature-sensitive products transported or stored within the supply chain.

Examples may include:

- Temperature-sensitive consumer products.
- Certain food and beverage products.
- Pharmaceutical or healthcare-related products.
- Specialised industrial materials.
- Other products with documented temperature-control requirements.

The applicable temperature range depends on the specific product, manufacturer instructions, applicable regulations and approved quality procedures.

Cargo AI must not apply one generic temperature range to every product.

This procedure is particularly relevant to Hub N – Delhi NCR, which supports regional distribution and temperature-sensitive products.

It also applies to temperature-controlled shipments moving through Hub W and Hub S.

## 3. Cold-Chain Requirements

Cold-chain transportation requires appropriate environmental conditions to be maintained throughout the relevant handling and transportation stages.

Depending on the product, these stages may include:

- Warehouse storage.
- Pre-dispatch preparation.
- Vehicle loading.
- Origin transportation.
- Port or airport handling.
- Main transportation.
- Transshipment.
- Destination handling.
- Final delivery.
- Receiving and storage.

A shipment's temperature history should be evaluated across all relevant stages for which monitoring evidence exists.

A shipment must not be assumed to have remained within its required temperature conditions merely because it was transported using a refrigerated vehicle or container.

## 4. Product-Specific Temperature Range Validation

Before evaluating temperature-monitoring data, Cargo AI must identify the applicable product-specific temperature range.

The system should retrieve:

- SKU ID.
- Product name or description.
- Product category.
- Handling classification.
- Minimum permitted temperature, where specified.
- Maximum permitted temperature, where specified.
- Applicable product-handling document.
- Document version.
- Effective date.
- Source authority.
- Product applicability.

### 4.1 Temperature Range Validation

Where an authorised source provides a minimum and maximum temperature:

- Read the documented minimum.
- Read the documented maximum.
- Verify the units.
- Confirm that both values apply to the exact product.
- Confirm that the information is current and authoritative.

The system must distinguish between:

- Verified temperature range.
- Incomplete temperature range.
- Missing temperature requirements.
- Conflicting temperature requirements.
- Outdated or inapplicable documentation.

If either the minimum or maximum temperature is missing, Cargo AI must not invent a replacement value.

### 4.2 Product-Specific Applicability

A temperature range applicable to one product must not automatically be applied to another product in the same category.

If product-handling documents conflict with SKU master information, the discrepancy must be escalated to qualified quality or compliance personnel.

## 5. Temperature Monitoring Evidence

Cargo AI should review available temperature-monitoring observations to understand the environmental conditions recorded during transportation.

Relevant evidence may include:

- Sensor ID.
- Shipment ID.
- Container or vehicle reference.
- Temperature reading.
- Measurement unit.
- Observation timestamp.
- Sensor location.
- Monitoring device type.
- Data source.
- Sensor calibration information, where available.
- Data quality status.
- Last communication timestamp.

The system should preserve the original observation and its source information.

A temperature value without a reliable timestamp or shipment association may not be sufficient to establish when or where a temperature condition occurred.

## 6. Temperature Excursion Identification

A temperature excursion is a recorded temperature condition outside the applicable product-specific temperature range.

Where a valid authorised range is available, Cargo AI may identify observations that fall below or above that range.

For a documented range:

- A reading below the minimum is a potential low-temperature excursion.
- A reading above the maximum is a potential high-temperature excursion.
- A reading within the range is an observation within the documented limits at that recorded time.

A single observation within the range does not prove that the shipment remained compliant throughout transportation.

Similarly, an out-of-range observation requires investigation and must not automatically be treated as a final product-quality determination.

## 7. Excursion Evidence Preservation

When a suspected excursion is identified, Cargo AI must preserve the original evidence.

The investigation record should include:

- Shipment ID.
- SKU ID.
- Product description.
- Container or vehicle reference.
- Sensor ID.
- Recorded temperature.
- Temperature unit.
- Applicable minimum and maximum range.
- Observation timestamp.
- Sensor location.
- Data source.
- Data quality status.
- First identified excursion time.
- Last identified excursion time.
- Available monitoring interval.
- Related tracking observations.

The original sensor observations must not be silently modified, replaced or deleted.

Where derived calculations are produced, the system should retain the original readings and document the calculation method.

## 8. Excursion Duration Assessment

Where sufficient monitoring observations exist, Cargo AI may estimate the duration of a suspected temperature excursion.

The calculation must be based on valid and sufficiently continuous observations.

### 8.1 Continuous Observation

If reliable records establish the beginning and end of an excursion:

Estimated Excursion Duration = Excursion End Time − Excursion Start Time

The system must identify whether the calculated duration represents:

- Directly observed continuous exposure.
- An estimated interval between sensor observations.
- A period with incomplete monitoring coverage.

### 8.2 Missing Observations

If sensor observations are missing between two readings, Cargo AI must not assume that the temperature remained constant.

For example, if the first reading is within range and a later reading is outside the range, the exact time the excursion began may be unknown.

The investigation should record:

- Last known in-range observation.
- First known out-of-range observation.
- Time gap between observations.
- Missing monitoring intervals.
- Uncertainty in excursion duration.

### 8.3 Repeated Excursions

Where multiple out-of-range periods occur, the system should preserve each event separately.

It must not combine separate events into one continuous excursion without supporting evidence.

## 9. Sensor Source and Data Quality

Temperature-monitoring information must be evaluated for reliability.

Cargo AI should check:

- Sensor identity.
- Sensor-to-shipment association.
- Timestamp accuracy.
- Measurement units.
- Missing readings.
- Duplicate readings.
- Implausible values.
- Device communication gaps.
- Data quality status.
- Sensor calibration or verification evidence, where available.

### 9.1 Duplicate Readings

Duplicate sensor observations should be identified and retained for investigation.

The system must distinguish repeated records from independent measurements.

### 9.2 Timezone Consistency

Temperature observations may use different time zones.

Cargo AI should normalise timestamps for chronological comparison while preserving the original timestamp and timezone information.

### 9.3 Unreliable Sensor Information

If the sensor source or data quality cannot be verified, the system must report the limitation.

It must not treat unreliable readings as confirmed evidence of compliant or non-compliant product conditions.

## 10. Cold-Chain Transportation Assessment

The transportation arrangement should be evaluated against product-specific handling requirements.

Relevant checks include:

- Suitable refrigerated equipment.
- Required temperature-control capability.
- Vehicle or container suitability.
- Monitoring arrangements.
- Loading procedures.
- Door-opening events, where recorded.
- Power or refrigeration interruptions, where recorded.
- Transit duration.
- Intermediate storage.
- Transshipment handling.
- Destination receiving arrangements.

A carrier's general ability to transport goods by sea, road or air does not automatically establish its capability to maintain the required product conditions.

The exact service and equipment capability must be verified.

## 11. Shipment Tracking and Temperature Correlation

Temperature evidence should be correlated with shipment movement where reliable information is available.

Cargo AI may compare:

- Temperature observation timestamps.
- Shipment tracking timestamps.
- Container or vehicle location.
- Transportation stage.
- Carrier updates.
- Disruption events.
- Handling or storage observations.

The purpose is to identify where and when a suspected excursion may have occurred.

However, a temperature sensor reading must not be assigned to a particular port, vehicle or handling stage unless the relevant sensor association and location evidence support that relationship.

If the shipment location is unknown, the system must preserve that uncertainty.

## 12. Risk and Business Impact Assessment

A suspected cold-chain excursion may create product-quality, operational, customer and financial risks.

Cargo AI should assess these risks without making a product safety determination.

### 12.1 Shipment Impact

Review:

- Shipment identity.
- Product category.
- Transportation stage.
- Latest tracking observation.
- Suspected excursion period.
- Monitoring coverage.
- Current shipment location, where verified.

### 12.2 Inventory Impact

Check:

- Available inventory.
- Reserved quantity.
- Related incoming stock.
- Other potentially affected shipments.
- Hub requirements.

Available Inventory = On-hand Quantity − Reserved Quantity

Inventory associated with a suspected excursion must be clearly flagged for qualified review.

Cargo AI must not automatically classify it as usable or unusable stock.

### 12.3 Customer Impact

Identify:

- Associated customer orders.
- Quantity potentially affected.
- Delivery commitments.
- Customer priority.
- Potential order delays.
- Alternative inventory availability.

### 12.4 Financial Impact

Potential financial exposure may include:

- Additional refrigerated storage.
- Special handling.
- Inspection expenses.
- Replacement procurement.
- Alternative transportation.
- Disposal or write-off costs, if determined by authorised personnel.
- Customer-service impact.
- Verified contractual penalties.

These are potential exposure categories, not automatic cost determinations.

## 13. Immediate Response to a Suspected Excursion

When a suspected temperature excursion is identified, Cargo AI must prioritise escalation rather than making an independent product-quality decision.

The system should:

1. Identify the affected shipment and SKU.
2. Retrieve the applicable product temperature requirements.
3. Preserve original sensor observations.
4. Record excursion time and duration information.
5. Verify sensor source and data quality.
6. Identify monitoring gaps.
7. Review the shipment's latest known location.
8. Flag the shipment for qualified review.
9. Escalate to the authorised quality and compliance personnel.
10. Preserve the investigation evidence and escalation status.

Any physical segregation, quarantine, release or handling action must follow the organisation's approved procedures and be carried out by authorised personnel.

Cargo AI must not independently instruct that goods be released, used, destroyed or declared safe or unsafe.

## 14. Cold-Chain Investigation Workflow

Cargo AI should follow this process.

**Step 1 – Identify the shipment**

Retrieve shipment ID, SKU, carrier, lane, transport mode and destination.

**Step 2 – Validate product requirements**

Retrieve the applicable product-specific temperature range and handling instructions.

**Step 3 – Verify the applicable source**

Check document authority, version, effective date and product applicability.

**Step 4 – Retrieve monitoring evidence**

Collect available sensor readings, timestamps, units and device references.

**Step 5 – Validate sensor association**

Confirm that the readings relate to the correct shipment, container or vehicle.

**Step 6 – Check data quality**

Identify missing, duplicated, stale or unreliable observations.

**Step 7 – Identify suspected excursions**

Compare valid readings against the authorised product-specific temperature range.

**Step 8 – Assess excursion duration**

Calculate or estimate duration only when sufficient evidence exists.

**Step 9 – Correlate shipment movement**

Compare sensor observations with tracking events and available location evidence.

**Step 10 – Assess business impact**

Identify potentially affected inventory, orders and delivery commitments.

**Step 11 – Escalate immediately**

Submit the evidence to qualified quality and compliance personnel.

**Step 12 – Preserve investigation state**

Record the findings, unresolved questions, escalation status and any authorised decisions.

## 15. Example Investigation

Consider a hypothetical refrigerated shipment identified as S003.

The shipment is reported to have experienced a temperature excursion during transportation.

Cargo AI should:

1. Retrieve shipment S003.
2. Identify the associated SKU and product category.
3. Retrieve the applicable product-specific temperature requirements.
4. Verify the source and validity of those requirements.
5. Retrieve all available sensor observations.
6. Record the sensor ID and shipment association.
7. Identify the first recorded out-of-range observation.
8. Preserve the relevant timestamps and temperature values.
9. Calculate an excursion duration only if the observations support it.
10. Identify missing readings and monitoring gaps.
11. Correlate the observations with shipment tracking information.
12. Identify potentially affected customer orders and inventory.
13. Prepare an evidence-based escalation report.
14. Escalate immediately to qualified quality and compliance personnel.

Cargo AI must not declare shipment S003 safe or unsafe.

The final product-quality assessment and any release decision belong to authorised personnel under approved procedures.

## 16. Relevant Cargo AI Data Sources

| Dataset | Application |
|---|---|
| Shipment Master | Shipment identity, route, carrier and transport mode |
| Tracking Events | Shipment movement and location observations |
| Carrier Records | Carrier identity and supported transportation modes |
| Lane/Port Records | Route and transportation reference information |
| Disruption & Weather Events | Relevant environmental and transportation disruptions |
| Customer Orders & SLA | Affected orders and delivery commitments |
| SKU Master | Product category and recorded handling requirements |
| Inventory Records | Potentially affected stock and available quantities |
| Purchase Orders | Incoming replenishment information |
| Customs Compliance Records | Customs status and related shipment holds |
| Knowledge Base Index | Applicable product-handling and escalation guidance |

The current synthetic dataset may not contain complete continuous sensor telemetry, sensor calibration records or detailed cold-chain monitoring history.

Where such evidence is unavailable, Cargo AI must identify the gap rather than invent temperature observations.

## 17. Agent Responsibilities and Restrictions

### Shipment Investigation Agent

May:

- Retrieve shipment details.
- Analyse tracking events.
- Identify transportation stages.
- Correlate shipment movement with monitoring timestamps.
- Identify missing or conflicting shipment evidence.

### Risk Assessment Agent

May:

- Identify suspected temperature excursions.
- Assess evidence completeness.
- Prioritise safety-related risks.
- Identify potentially affected orders and inventory.
- Escalate quality concerns.

### Inventory & Sourcing Agent

May:

- Identify potentially affected inventory.
- Check alternative available stock.
- Review approved supplier options.
- Evaluate replenishment possibilities.

It must not classify potentially affected inventory as usable without authorised quality confirmation.

### Mitigation Planning Agent

May:

- Compare alternative transportation arrangements.
- Evaluate refrigerated handling requirements.
- Assess potential additional costs.
- Prepare recommendations for authorised review.

### Prohibited Actions

No agent may:

- Declare goods safe or unsafe.
- Approve product release.
- Override product temperature requirements.
- Invent missing temperature readings.
- Treat missing sensor data as proof of compliance.
- Ignore suspected excursions.
- Modify original sensor evidence.
- Approve disposal or destruction.
- Bypass quality or compliance procedures.
- Make unauthorised customer or supplier commitments.

## 18. Escalation Conditions

Immediate escalation to qualified quality and compliance personnel is required when:

- A temperature reading falls outside the applicable documented range.
- A suspected excursion is identified.
- The product-specific temperature range is missing or contradictory.
- Sensor readings are unreliable or incomplete.
- The sensor-to-shipment association is uncertain.
- Monitoring gaps prevent a reliable assessment.
- Temperature-control equipment may have failed.
- Potentially affected inventory is required for customer orders or production.
- A product-quality decision is required.
- An authorised release or handling decision is pending.

The escalation record should contain:

- Shipment ID.
- SKU ID.
- Product description.
- Applicable temperature range.
- Source document and version.
- Sensor ID.
- Container or vehicle reference.
- Recorded temperature observations.
- Temperature units.
- Excursion start and end information.
- Estimated or confirmed duration.
- Monitoring gaps.
- Data quality status.
- Sensor source.
- Relevant tracking observations.
- Potentially affected inventory.
- Affected customer orders.
- Unresolved questions.
- Escalation timestamp.
- Assigned quality or compliance team.
- Authorised decision status.

## 19. Key Decision Principles

1. Review the product-specific temperature range and monitoring evidence.
2. Verify the authority and applicability of product-handling instructions.
3. Preserve the excursion time, duration, sensor source and data quality.
4. Retain original sensor observations and timestamps.
5. Distinguish confirmed readings from estimated or missing monitoring periods.
6. Correlate temperature evidence with shipment movement only when supported.
7. Do not declare goods safe or unsafe.
8. Flag potentially affected inventory for qualified review.
9. Place product-quality decisions with qualified quality and compliance personnel.
10. Escalate any suspected excursion immediately under approved procedures.

## 20. Document Limitations

This document provides synthetic classroom guidance for cold-chain monitoring and suspected temperature-excursion investigation.

It does not establish product-specific safety thresholds, acceptable excursion durations, product stability, shelf life, regulatory release criteria or product disposition decisions.

Actual temperature requirements and product-quality decisions must be verified by authorised quality, manufacturer and compliance personnel.

**End of Document – Cold-Chain Handling Procedure**