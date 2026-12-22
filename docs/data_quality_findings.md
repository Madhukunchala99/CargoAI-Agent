
# Cargo AI - Data Quality Findings

## Audit 1: Structural Validation

- Total datasets: 14
- Total dataset records: 23,636
- Duplicate IDs: 0 across all 13 checked ID fields
- Invalid foreign-key references: 0 across all 13 checked relationships
- Invalid hub references: 0

## Audit 2: Missing Values

| Dataset | Column | Missing records |
|---|---|---:|
| Shipment Master | actual_arrival_utc | 411 |
| SKU Master | temperature_min_c | 120 |
| SKU Master | temperature_max_c | 120 |
| SKU Master | compatible_sku_ids | 129 |

These values require contextual handling, not automatic replacement.

## Audit 3: Carrier-Mode Compatibility

- Total shipments: 500
- Mismatched shipment records: 177
- Road mismatches: 86
- Air mismatches: 51
- Sea mismatches: 40
- Shipment/lane mode mismatches: 0

### Decision

Preserve all original records.

Flag carrier-mode conflicts during shipment investigation and prevent unverified carrier recommendations.

Do not automatically modify shipment carrier assignments or transport modes.

### Status

Structural validation completed.
Semantic validation in progress.
