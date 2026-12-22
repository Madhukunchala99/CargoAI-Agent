# Cargo AI – Clean Synthetic Dataset Pack

This pack contains 14 clean, linked CSV datasets and 15 synthetic knowledge-base documents.

## Record counts
- 01_shipment_master.csv: 500 records
- 02_tracking_events.csv: 20,000 records
- 03_carrier_records.csv: 15 records
- 04_lane_port_records.csv: 50 records
- 05_disruption_weather_events.csv: 200 records
- 06_customer_orders_sla.csv: 1,000 records
- 07_purchase_orders.csv: 400 records
- 08_supplier_records.csv: 30 records
- 09_sku_master.csv: 150 records
- 10_inventory_records.csv: 450 records
- 11_customs_compliance_records.csv: 500 records
- 12_freight_rate_cost_records.csv: 300 records
- 13_logistics_budgets.csv: 36 records
- 14_knowledge_base_index.csv: 15 records

## Network scope
- Hubs: 3 (Mumbai, Chennai, Delhi NCR)
- Transport modes: Sea, Road, Air
- Historical observation window: approximately 12 months
- Knowledge-base documents: 15 (synthetic classroom material)

## Data quality
The operational CSVs are generated as clean baseline data:
- Primary identifiers are unique within each dataset.
- Foreign-key references use IDs from the related datasets.
- Required fields are populated.
- Timestamps use UTC ISO-8601 format where applicable.
- Monetary values are represented in INR unless otherwise stated.

No intentionally corrupted, duplicate, missing or contradictory records are inserted into the clean baseline. Create separate test fixtures when evaluating data-quality failure scenarios.

## Important limitations
All organisations, carriers, customers, suppliers, shipments, events, prices, contracts and policies are synthetic.
The knowledge-base documents are classroom examples, not real contracts, legal guidance, customs advice or product-safety instructions.
Do not use this data for real-world logistics decisions.

## Main identifiers
- shipment_id: shipment master, tracking events, customer orders, customs records
- carrier_id: carrier records, shipment master, freight rates
- lane_id: lane/port records, shipment master, disruption events, freight rates
- sku_id: SKU master, shipment master, customer orders, purchase orders, inventory
- supplier_id: supplier records, purchase orders
- hub_id: hub references in inventory, purchase orders and budgets
- document_id: knowledge-base index and document files
