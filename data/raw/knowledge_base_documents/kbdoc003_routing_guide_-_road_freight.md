# Routing Guide – Road Freight

**Document ID:** KBDOC003  
**Version:** 1.0  
**Document Type:** Routing Guide  
**Transport Mode:** Road Freight  
**Source:** Synthetic Classroom Material  
**Project:** Cargo AI – Agentic Supply Chain Risk Intelligence and Decision Support System

---

## 1. Purpose

This document establishes a structured framework for evaluating road-freight transportation routes, assessing vehicle suitability, identifying road-related disruptions and supporting delivery planning.

It helps Cargo AI investigate road shipment delays, compare alternative routes, assess vehicle capacity, identify delivery constraints and recommend operational mitigation options.

This document provides synthetic classroom guidance. It is not a live road-routing instruction, vehicle assignment or authorised transportation schedule.

## 2. Scope

This guide applies to:

- Domestic road transportation.
- Hub-to-hub transfers.
- Regional distribution.
- First-mile and last-mile transportation.
- Delivery of industrial and automotive components.
- Transportation of consumer goods.
- Temperature-sensitive cargo movement.
- Road closures and traffic disruptions.
- Vehicle capacity and delivery-window planning.

It supports the three Cargo AI operational hubs:

- **Hub W – Mumbai Gateway:** Movement of imported electronic components and machinery parts to relevant operational destinations.
- **Hub S – Chennai:** Domestic road transportation, automotive parts movement and production support.
- **Hub N – Delhi NCR:** Regional distribution of consumer goods and temperature-sensitive products.

The actual origin, destination and transportation route must be obtained from shipment and lane records. A hub's location alone does not establish an approved road route.

## 3. Road Route Components

A road-freight movement may involve several operational stages.

### 3.1 Origin Hub

The origin hub is the location where cargo is prepared and released for road transportation.

The system should verify:

- Shipment identity.
- Origin hub.
- Cargo availability.
- Loading readiness.
- Vehicle suitability.
- Required documentation.
- Dispatch schedule.
- Handling instructions.

A shipment that has not been released from its origin hub should not be treated as an active road movement.

### 3.2 Intermediate Stops

Some road routes may involve intermediate locations for operational or logistical purposes.

Examples include:

- Distribution centres.
- Cross-docking facilities.
- Consolidation points.
- Approved transfer hubs.
- Delivery staging locations.

Where intermediate stops are recorded, Cargo AI should verify their relevance to the shipment and identify any additional handling or waiting-time exposure.

### 3.3 Destination Hub

The destination hub is the intended receiving location for the road shipment.

The system should check:

- Destination hub identity.
- Delivery-window requirements.
- Receiving capacity.
- Unloading arrangements.
- Product handling requirements.
- Final delivery confirmation.

Arrival at a destination hub should not automatically be treated as completed delivery unless the relevant delivery evidence supports that status.

## 4. Lane and Carrier Validation

Before analysing a road shipment, Cargo AI must validate its transportation details.

| Attribute | Validation requirement |
|---|---|
| Shipment ID | Confirm the shipment identity. |
| Origin | Verify the recorded origin location. |
| Destination | Verify the delivery destination. |
| Lane ID | Match the shipment to the lane master. |
| Carrier ID | Verify the assigned carrier. |
| Transport mode | Confirm Road transportation. |
| Vehicle type | Verify the required vehicle configuration. |
| Cargo type | Identify product and handling requirements. |
| Delivery hub | Confirm the correct receiving hub. |
| Route status | Identify planned, active or completed movement. |

The carrier record must be checked to confirm that the assigned carrier supports road transportation.

If a shipment uses road transportation but its assigned carrier does not list road as a supported mode, the system must flag the mismatch.

It must not assume that a carrier can provide a transportation service simply because the carrier exists in the master dataset.

## 5. Vehicle Type and Capacity Assessment

Vehicle selection is an important factor in road transportation.

The vehicle must be suitable for the cargo's physical characteristics, quantity and handling requirements.

The system should consider:

- Vehicle type.
- Permitted payload capacity.
- Cargo volume.
- Shipment quantity.
- Loading configuration.
- Packaging requirements.
- Special handling needs.
- Temperature-control requirements.
- Loading and unloading compatibility.

### 5.1 Vehicle Capacity

Where verified vehicle capacity and shipment weight are available, the system may calculate capacity utilisation.

Capacity Utilisation (%) = (Shipment Load / Available Vehicle Capacity) × 100

The calculation must use consistent measurement units.

For example, weight should not be compared directly with a volume-based capacity limit.

If shipment weight, dimensions or vehicle capacity are unavailable, the system must report that capacity feasibility cannot be confirmed.

### 5.2 Vehicle Suitability

Vehicle selection must consider cargo requirements.

Examples:

- Fragile products may require appropriate protective handling.
- Temperature-sensitive goods may require a suitable refrigerated transportation arrangement.
- Large machinery components may require vehicles with adequate payload and loading arrangements.
- Automotive components may require suitable packaging and secure loading.

A vehicle that meets the capacity requirement may still be unsuitable if it does not meet the cargo-handling requirements.

## 6. Road Restrictions and Route Feasibility

Road transportation can be affected by physical, regulatory and operational restrictions.

Potential restrictions include:

- Road closures.
- Bridge and height restrictions.
- Vehicle weight limits.
- Restricted-entry zones.
- Traffic congestion.
- Construction activity.
- Weather-related road conditions.
- Local transportation restrictions.
- Restricted delivery hours.

Cargo AI should examine available road authority bulletins, carrier advisories and disruption records.

A route must not be treated as available solely because it exists in a lane master or historical dataset.

The system should distinguish:

1. Verified route availability.
2. Historical route availability.
3. Potential alternative routes.
4. Unverified route information.
5. Confirmed route restrictions.

If current road conditions cannot be verified, the system must clearly state that the route's present availability is unknown.

## 7. Transit-Time Estimation

Road transit duration depends on route distance, traffic, vehicle restrictions, loading operations, rest requirements and delivery conditions.

Cargo AI should consider:

- Planned departure.
- Expected arrival.
- Actual departure and arrival observations.
- Historical lane transit time.
- Intermediate stops.
- Road restrictions.
- Weather conditions.
- Loading and unloading delays.

Where reliable timestamps are available:

Actual Transit Duration = Actual Arrival Time − Actual Departure Time

The calculation must use consistent time zones and valid timestamps.

Historical transit duration may be used as a reference for estimation, but it must not be presented as a guaranteed arrival time.

### 7.1 Delivery-Window Assessment

Some customer orders require delivery within a specified time window.

The system should verify:

- Committed delivery date.
- Required delivery window.
- Estimated arrival.
- Receiving hub operating conditions, when available.
- Customer order priority.
- Potential SLA consequences.

A shipment may arrive at the destination region but still miss its required delivery window.

The system should distinguish transportation arrival from confirmed customer delivery.

## 8. Road Disruption Investigation

Road-freight operations may be affected by:

- Road closures.
- Traffic congestion.
- Severe rainfall.
- Flooding.
- Accidents.
- Infrastructure restrictions.
- Labour disruptions.
- Vehicle breakdowns.
- Local transportation restrictions.

Cargo AI should correlate disruption evidence with the shipment's actual route and relevant time period.

For each disruption, the system should identify:

- Event location.
- Event type.
- Event start and end time.
- Affected road or lane.
- Source authority.
- Last update time.
- Evidence reliability.
- Potential shipment impact.

A road disruption in the same city does not automatically prove that a particular shipment is affected.

The affected route segment must be validated before associating the event with the shipment.

## 9. Cargo Handling and Special Requirements

Road-route evaluation must consider the physical and operational requirements of the cargo.

### 9.1 Standard Cargo

For standard cargo, the system should check:

- Packaging suitability.
- Loading capacity.
- Securement requirements.
- Vehicle suitability.
- Delivery handling requirements.

### 9.2 Fragile Cargo

For fragile cargo, the system should consider:

- Appropriate packaging.
- Vibration and handling exposure.
- Secure loading.
- Protection against physical damage.
- Suitable unloading arrangements.

### 9.3 Temperature-Sensitive Cargo

For temperature-sensitive cargo, the system should verify:

- Product-specific temperature requirements.
- Refrigerated vehicle capability.
- Temperature-monitoring arrangements.
- Sensor evidence.
- Excursion duration and timestamps.
- Data quality.

A suspected temperature excursion must be escalated to qualified quality and compliance personnel.

Cargo AI must not independently declare goods safe or unsafe.

## 10. Road-Freight Cost Assessment

Road transportation cost comparisons may include:

- Base transportation rate.
- Distance-related charges.
- Vehicle-specific charges.
- Additional handling expenses.
- Expedite charges.
- Waiting-time charges, where documented.
- Other verified contractual expenses.

The freight rate dataset may support comparisons using carrier, lane, transport mode and rate validity.

Before calculating a proposed transportation cost, Cargo AI should:

1. Verify the carrier.
2. Confirm the applicable lane.
3. Confirm Road as the transportation mode.
4. Check the rate's effective period.
5. Verify currency.
6. Identify applicable additional charges.
7. Compare estimated cost with available budget.

Unverified rates must not be presented as confirmed commercial quotations.

## 11. Alternative Route Evaluation

When a road shipment is delayed, Cargo AI may identify alternative routes for evaluation.

Possible alternatives may involve:

- Different road corridors.
- Alternative approved delivery hubs.
- Different transportation schedules.
- Approved carrier alternatives.
- Hub-to-hub transfer options.

Every alternative must be assessed against:

| Factor | Evaluation |
|---|---|
| Route availability | Is current availability verified? |
| Transit duration | What is the estimated time? |
| Road restrictions | Are there applicable restrictions? |
| Carrier capability | Can the carrier support the movement? |
| Vehicle capacity | Is sufficient capacity confirmed? |
| Cargo suitability | Are handling requirements satisfied? |
| Cost | What additional expenditure is expected? |
| Delivery window | Will the alternative meet the commitment? |
| Compliance | Are all required controls satisfied? |

An alternative with shorter transit time should not automatically be selected if it introduces higher cost, insufficient capacity or handling risks.

All route changes require authorised planner review.

## 12. Road-Freight Investigation Workflow

Cargo AI should follow this process when investigating a road shipment delay.

**Step 1 – Shipment identification**

Retrieve shipment ID, carrier, origin, destination, lane, mode and current status.

**Step 2 – Lane verification**

Confirm that the shipment's recorded lane matches the intended transportation movement.

**Step 3 – Carrier validation**

Check whether the assigned carrier supports road transportation.

**Step 4 – Vehicle suitability**

Review vehicle type, cargo quantity, capacity and special handling requirements.

**Step 5 – Tracking analysis**

Examine dispatch, departure, intermediate and delivery observations.

**Step 6 – Transit analysis**

Compare observed transit duration with historical lane performance and documented commitments.

**Step 7 – Disruption investigation**

Review relevant road closures, traffic restrictions, weather and operational advisories.

**Step 8 – Business impact assessment**

Identify affected customer orders, delivery commitments and inventory requirements.

**Step 9 – Alternative route comparison**

Evaluate feasible routes, cost, time, capacity and compliance requirements.

**Step 10 – Human approval**

Present findings and recommendations to an authorised logistics planner.

## 13. Example Investigation

Consider a hypothetical road shipment transporting automotive components from Hub S – Chennai to another operational destination.

The shipment has not reached its expected delivery location.

Cargo AI should:

1. Retrieve the shipment and identify its carrier.
2. Verify that the assigned carrier supports road transportation.
3. Confirm the origin, destination and lane.
4. Check vehicle type and cargo capacity information.
5. Review the latest tracking observations.
6. Investigate relevant road closure and weather records.
7. Compare expected transit time with historical lane performance.
8. Identify affected customer orders and production requirements.
9. Compare possible alternative routes and transportation costs.
10. Prepare a recommendation for authorised planner review.

If no current vehicle or route availability evidence exists, Cargo AI must report that availability as unknown.

It must not claim that an alternative vehicle has been reserved or that a new route is operationally confirmed.

## 14. Relevant Cargo AI Data Sources

| Dataset | Application |
|---|---|
| Shipment Master | Shipment origin, destination, carrier and mode |
| Tracking Events | Dispatch, movement and delivery observations |
| Carrier Records | Carrier identity and supported modes |
| Lane/Port Records | Lane and route information |
| Disruption & Weather Events | Road and weather disruption evidence |
| Customer Orders & SLA | Delivery commitments and customer impact |
| Freight Rate & Cost Records | Road transportation cost comparison |
| Inventory Records | Stock availability and destination requirements |
| SKU Master | Product category and handling requirements |
| Knowledge Base Index | Routing and operational document metadata |

## 15. Agent Responsibilities and Restrictions

The Shipment Investigation Agent may:

- Retrieve road shipment information.
- Validate lane and carrier details.
- Analyse tracking events.
- Identify possible route disruptions.
- Compare observed and historical transit performance.
- Highlight vehicle and cargo information gaps.

The Risk Assessment Agent may:

- Assess delivery delay exposure.
- Identify affected customer orders.
- Evaluate stock and production impact.
- Prioritise operational risks.

The Mitigation Planning Agent may:

- Compare alternative road routes.
- Evaluate vehicle and capacity requirements.
- Estimate transportation cost differences.
- Present delivery-time and cost trade-offs.

No agent may:

- Book a vehicle automatically.
- Change a shipment route without approval.
- Assign an unverified carrier.
- Assume vehicle capacity is available.
- Ignore road or regulatory restrictions.
- Claim current route availability without evidence.
- Approve additional transportation expenditure.

All consequential transportation changes require human approval.

## 16. Escalation Conditions

Escalation is required when:

- The assigned carrier does not support road transportation.
- Vehicle capacity or suitability cannot be verified.
- A road closure affects the shipment's route.
- Tracking information is missing or contradictory.
- A shipment is likely to miss its committed delivery window.
- Temperature-sensitive cargo has a suspected excursion.
- An alternative route requires additional operational resources.
- The estimated cost exceeds the available budget.
- Current route or vehicle availability remains unknown.

The escalation record should include shipment ID, carrier ID, lane, affected location, event timestamp, supporting evidence, delivery impact, proposed alternative and approval status.

## 17. Key Decision Principles

1. Validate the lane, carrier and delivery hub before analysing the route.
2. Verify carrier capability for road transportation.
3. Check vehicle capacity using consistent units.
4. Consider product handling requirements during vehicle selection.
5. Validate road restrictions against the actual shipment route.
6. Treat unverified route and vehicle availability as unknown.
7. Use historical transit data as a reference, not a guarantee.
8. Distinguish estimated arrival from confirmed delivery.
9. Compare cost, time, capacity and compliance before recommending alternatives.
10. Require authorised human approval for all consequential route changes.

## 18. Document Limitations

This document provides generic synthetic classroom guidance for road-freight analysis.

It does not establish live road conditions, approved vehicle assignments, verified carrier capacity, guaranteed transit durations, commercial quotations or authorised route instructions.

Operational decisions must use current and verified carrier, road authority, customer and company information.

**End of Document – Routing Guide: Road Freight**