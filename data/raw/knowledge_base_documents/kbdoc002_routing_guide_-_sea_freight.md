# Routing Guide – Sea Freight

**Document ID:** KBDOC002  
**Version:** 1.0  
**Document Type:** Routing Guide  
**Transport Mode:** Sea Freight  
**Source:** Synthetic Classroom Material  
**Project:** Cargo AI – Agentic Supply Chain Risk Intelligence and Decision Support System

---

## 1. Purpose

This document establishes a structured framework for evaluating sea-freight transportation routes, identifying potential maritime disruptions and supporting shipment-routing decisions.

It helps Cargo AI investigate shipment delays, assess port congestion, examine transshipment risks, compare route performance and prepare evidence-based recommendations.

This guide is intended for classroom decision-support scenarios. It is not a live carrier routing instruction or an authorised shipping schedule.

## 2. Scope

This guide applies to sea-freight shipments involving:

- International imports.
- Export consignments.
- Port-to-port transportation.
- Transshipment operations.
- Containerised cargo.
- Port congestion and vessel delays.
- Maritime weather disruptions.
- Sea-freight cost and service comparisons.

It supports the Cargo AI operational hubs:

- **Hub W – Mumbai Gateway:** Imported electronic components and machinery parts.
- **Hub S – Chennai:** Automotive parts and export consignments.
- **Hub N – Delhi NCR:** Regional distribution requiring inbound transportation through applicable ports and onward movement.

The actual port, origin, destination and route must be obtained from shipment and lane records. Hub names must not be treated as proof of a particular shipping route.

## 3. Sea-Freight Route Components

A sea-freight route may contain multiple transportation stages.

### 3.1 Origin Port

The origin port is the port where the cargo is received for maritime transportation.

The system should examine:

- Origin port identity.
- Cargo receiving status.
- Export documentation status.
- Vessel departure schedule, when verified.
- Port congestion indicators.
- Weather-related restrictions.
- Departure delays.

A shipment that has not departed its origin port may require a different investigation from a shipment delayed during ocean transit.

### 3.2 Transshipment Port

A transshipment port is an intermediate port where cargo may be transferred between vessels or transportation services.

The system should investigate:

- Planned transshipment locations.
- Arrival and departure observations.
- Transshipment dwell time.
- Missed or delayed connections.
- Port congestion.
- Changes to the next transportation leg.

Multiple transshipment stages can increase coordination complexity and introduce additional delay exposure.

### 3.3 Destination Port

The destination port is the port where the maritime transportation stage ends.

The investigation should examine:

- Vessel arrival evidence.
- Port congestion.
- Discharge status.
- Customs and documentation status.
- Container availability.
- Destination handling capacity.
- Further transportation requirements.

Arrival at the destination port does not necessarily mean the shipment has been delivered to its final destination.

## 4. Route Identification and Validation

Before analysing a sea-freight shipment, Cargo AI must validate its route.

The following attributes should be checked:

| Attribute | Validation |
|---|---|
| Shipment ID | Confirm shipment identity. |
| Origin | Verify the recorded origin. |
| Destination | Verify the recorded destination. |
| Lane ID | Match the shipment with the lane master. |
| Carrier ID | Confirm the assigned carrier. |
| Transport mode | Confirm that the shipment is recorded as Sea. |
| Transshipment points | Identify intermediate ports, where available. |
| Container type | Verify the required container configuration. |
| Cargo category | Identify product and handling requirements. |
| Route status | Distinguish planned, active and completed transportation stages. |

The assigned carrier's supported transportation modes must be checked.

If a shipment is classified as sea freight but the carrier record does not support sea transportation, Cargo AI must flag the mismatch rather than assume the assignment is valid.

## 5. Planned Transit Time and Historical Performance

Sea-freight transit time may vary because of route distance, vessel schedules, port congestion, weather conditions and transshipment activities.

Cargo AI should compare:

- Planned transit duration.
- Documented carrier commitment.
- Actual observed departure.
- Actual observed arrival, when available.
- Historical lane transit duration.
- Port dwell time.
- Transshipment delays.
- ETA revisions.

Historical lane performance can help identify unusual delays.

However, historical averages are not guaranteed future transit times and must not be presented as contractual commitments.

### 5.1 Transit Duration

Where reliable timestamps are available:

Actual Transit Duration = Actual Arrival Time − Actual Departure Time

The system must use consistent time zones and valid event timestamps.

If actual arrival is unavailable, the completed transit duration cannot be calculated.

### 5.2 Port Dwell Time

Port dwell time represents the duration cargo or a container remains at a port or terminal during a defined operational stage.

Where reliable entry and exit timestamps are available:

Port Dwell Time = Port Exit Time − Port Entry Time

The system should distinguish:

- Waiting for vessel departure.
- Waiting for discharge.
- Customs-related holds.
- Container handling delays.
- Waiting for onward transportation.

These conditions may have different operational causes and require different mitigation options.

## 6. Port Congestion Investigation

Port congestion can affect vessel schedules, cargo handling and onward transportation.

Cargo AI should evaluate congestion using available evidence such as:

- Port congestion advisories.
- Historical port dwell.
- Vessel arrival and departure observations.
- Cargo discharge records.
- Terminal operational updates.
- Disruption event records.

A port congestion event should only be linked to a shipment when the shipment's route actually uses the affected port and the event's location and time window are relevant.

An advisory mentioning a port does not automatically prove that every shipment passing through the region is delayed.

The system should preserve:

- Advisory source.
- Publication timestamp.
- Event validity period.
- Affected port.
- Affected transportation stage.
- Evidence reliability.
- Last verification time.

If advisory information is outdated or contradictory, the system must report the uncertainty and seek updated evidence.

## 7. Weather and Maritime Disruption Assessment

Sea-freight operations may be affected by:

- Severe weather.
- Cyclones and storms.
- High sea conditions.
- Port closures.
- Navigation restrictions.
- Vessel schedule changes.
- Port congestion.
- Labour disruptions.
- Equipment or terminal operational issues.

Cargo AI should correlate weather and disruption records with the shipment's actual route and relevant travel period.

The system should distinguish between:

1. Confirmed disruption affecting the shipment.
2. Potential disruption near the shipment's route.
3. Historical disruption with no current applicability.
4. Unverified advisory information.

A weather event near a port is not sufficient evidence that a particular vessel or shipment has been delayed.

## 8. Container and Cargo Handling Requirements

Sea-freight route selection must consider the cargo's physical and operational requirements.

Relevant considerations include:

### 8.1 Standard Containers

The system should verify whether the available container type and capacity meet the shipment's requirements.

### 8.2 Temperature-Controlled Containers

Temperature-sensitive cargo may require refrigerated container facilities and continuous temperature monitoring.

Cargo AI must check:

- Product-specific temperature requirements.
- Required container handling capability.
- Monitoring evidence.
- Temperature excursion reports.
- Availability of appropriate handling facilities.

If a temperature excursion is suspected, the system must immediately escalate the matter to qualified quality and compliance personnel.

It must not independently declare cargo safe or unsafe.

### 8.3 Fragile and Special-Handling Cargo

For fragile or specialised products, the system should consider:

- Handling restrictions.
- Packaging requirements.
- Loading and unloading conditions.
- Cargo segregation.
- Equipment suitability.
- Additional handling risks.

A lower-cost route must not be recommended if it violates documented cargo-handling requirements.

## 9. Sea-Freight Route Comparison

When a shipment faces a potential delay, Cargo AI may compare alternative transportation routes.

The comparison should consider:

| Evaluation factor | Purpose |
|---|---|
| Transit duration | Estimate the transportation time. |
| Port congestion | Identify potential waiting time. |
| Transshipment count | Understand additional handling and connection exposure. |
| Carrier capability | Verify whether the carrier supports the route and service. |
| Freight cost | Compare transportation expenses. |
| Demurrage | Consider applicable container-related port charges. |
| Detention | Consider applicable container-related equipment charges. |
| Cargo suitability | Verify container and handling requirements. |
| Customer impact | Assess affected orders and delivery commitments. |
| Compliance | Confirm documentation and regulatory requirements. |

A route with a shorter estimated transit time is not automatically the best option.

The system should explain the trade-off between transportation time, cost, capacity, compliance and operational reliability.

All route changes require authorised planner review.

## 10. Sea-Freight Cost Considerations

The following cost components may be relevant:

- Base freight rate.
- Expedite surcharge, where applicable.
- Demurrage per day.
- Detention per day.
- Additional handling charges, when documented.
- Onward transportation expenses.

The freight rate dataset can support comparisons using carrier, lane, transport mode and effective validity period.

The system must:

1. Confirm the rate applies to the relevant carrier and lane.
2. Confirm the transport mode.
3. Verify the rate's effective period.
4. Identify the applicable currency.
5. Distinguish base charges from additional charges.
6. Avoid double-counting charges.
7. Compare proposed expenses with available budget.

Demurrage and detention must not be treated as interchangeable. Their applicability depends on the relevant contractual and operational terms.

## 11. Sea-Freight Investigation Workflow

Cargo AI should follow this process when investigating a delayed sea-freight shipment.

**Step 1 – Shipment identification**

Retrieve shipment ID, carrier, lane, origin, destination, cargo and current status.

**Step 2 – Route validation**

Confirm the planned ports, transshipment points and transportation mode.

**Step 3 – Carrier verification**

Check carrier identity and sea-freight capability.

**Step 4 – Tracking analysis**

Review vessel departure, transshipment, destination arrival and latest tracking events.

**Step 5 – Transit and dwell analysis**

Compare observed durations with historical lane performance and documented commitments.

**Step 6 – Disruption investigation**

Retrieve relevant port congestion, weather and operational disruption evidence.

**Step 7 – Cargo requirement validation**

Check container suitability, handling instructions and temperature-control requirements.

**Step 8 – Business impact assessment**

Identify affected customer orders, SLA commitments, inventory levels and production dependencies.

**Step 9 – Mitigation comparison**

Evaluate feasible route alternatives, transportation costs, potential delay reduction and operational constraints.

**Step 10 – Human review**

Present findings and recommendations to an authorised logistics planner for approval.

## 12. Example Investigation

Consider a hypothetical imported electronic-components shipment assigned to a sea-freight carrier.

The shipment has not departed its origin port as expected, and its estimated arrival has been revised.

Cargo AI should:

1. Retrieve the shipment and verify its assigned carrier.
2. Confirm the origin port and destination port.
3. Identify whether the shipment has a transshipment stage.
4. Examine tracking observations and ETA revisions.
5. Retrieve relevant port congestion and weather records.
6. Compare the shipment's lane performance with historical observations.
7. Identify affected customer orders and production requirements.
8. Estimate potential additional freight and delay-related expenses.
9. Compare available mitigation options.
10. Present an evidence-based recommendation for planner approval.

If there is no verified alternative vessel or route availability, the system must report that availability as unknown.

It must not claim that a rerouting option is confirmed merely because an alternative route exists in historical records.

## 13. Relevant Cargo AI Data Sources

| Dataset | Application |
|---|---|
| Shipment Master | Shipment route, carrier, mode and current status |
| Tracking Events | Vessel and shipment milestone observations |
| Carrier Records | Carrier identity and supported transportation modes |
| Lane/Port Records | Origin, destination and route information |
| Disruption & Weather Events | Port and weather disruption evidence |
| Customer Orders & SLA | Delivery commitments and customer impact |
| Freight Rate & Cost Records | Freight and additional cost comparison |
| Customs & Compliance Records | Customs status and documentation holds |
| SKU Master | Cargo category and handling requirements |
| Knowledge Base Index | Routing and contract document metadata |

## 14. Agent Responsibilities and Restrictions

The Shipment Investigation Agent may:

- Retrieve sea-freight shipment information.
- Analyse tracking events.
- Investigate origin, transshipment and destination delays.
- Compare historical lane performance.
- Identify relevant port and weather disruptions.
- Highlight missing route and carrier information.

The Risk Assessment Agent may:

- Assess customer and production impact.
- Identify inventory and delivery exposure.
- Prioritise disrupted shipments.

The Mitigation Planning Agent may:

- Compare alternative sea routes.
- Evaluate cost and transit-time trade-offs.
- Estimate freight, demurrage and detention exposure where terms and rates are available.
- Prepare recommendations for human review.

No agent may:

- Book a vessel or container.
- Change the shipment route automatically.
- Change the carrier assignment without approval.
- Assume alternative vessel capacity exists.
- Ignore cargo-handling or compliance restrictions.
- Present historical schedules as current availability.
- Approve additional freight expenditure.

## 15. Escalation Conditions

Escalation is required when:

- A shipment has an unexplained departure delay.
- Port congestion significantly affects the planned route.
- Tracking information is missing or contradictory.
- A carrier capability mismatch is identified.
- A transshipment connection is at risk.
- Temperature-controlled cargo has a suspected excursion.
- Customs documentation is incomplete or held.
- A proposed alternative route requires additional cost or operational approval.
- Current route availability cannot be verified.

The escalation report should contain shipment ID, carrier, lane, affected port, event time, supporting evidence, business impact, proposed action and approval status.

## 16. Key Decision Principles

1. Validate the shipment's actual route before linking disruption events.
2. Confirm carrier capability before evaluating transportation suitability.
3. Distinguish port arrival from final shipment delivery.
4. Use historical transit information as analytical evidence, not a guarantee.
5. Validate event timestamps and time zones before calculating delays.
6. Consider cargo-handling and temperature requirements in every route comparison.
7. Verify rate applicability before calculating freight expenses.
8. Treat unverified route and vessel availability as unknown.
9. Preserve conflicting and outdated evidence for investigation.
10. Require authorised human approval for route changes and financial commitments.

## 17. Document Limitations

This document provides generic synthetic classroom guidance for sea-freight analysis.

It does not establish actual vessel schedules, port operating conditions, approved carrier routes, guaranteed transit times, live capacity, contractual charges or authorised shipping instructions.

Operational decisions must be based on current, verified carrier, port, regulatory and company information.

**End of Document – Routing Guide: Sea Freight**