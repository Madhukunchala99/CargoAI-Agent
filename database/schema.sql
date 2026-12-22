-- Run after creating cargo_ai database. Source data is imported with scripts/import_datasets.py.
CREATE TABLE carriers (
	carrier_id VARCHAR(80) NOT NULL, 
	carrier_name TEXT, 
	modes_served TEXT, 
	service_level TEXT, 
	on_time_performance_pct FLOAT, 
	reliability_score FLOAT, 
	contact_email TEXT, 
	active_status TEXT, 
	PRIMARY KEY (carrier_id)
);

CREATE TABLE hubs (
	hub_id VARCHAR(80) NOT NULL, 
	name VARCHAR(100), 
	PRIMARY KEY (hub_id)
);

CREATE TABLE knowledge_documents (
	document_id VARCHAR(80) NOT NULL, 
	title TEXT, 
	document_type TEXT, 
	version TEXT, 
	effective_date VARCHAR(100), 
	expiry_date VARCHAR(100), 
	applicable_carrier TEXT, 
	applicable_lane TEXT, 
	applicable_product_category TEXT, 
	file_name TEXT, 
	source_label TEXT, 
	summary TEXT, 
	PRIMARY KEY (document_id)
);

CREATE TABLE lanes (
	lane_id VARCHAR(80) NOT NULL, 
	origin_location TEXT, 
	destination_location TEXT, 
	origin_port_or_hub TEXT, 
	destination_port_or_hub TEXT, 
	mode TEXT, 
	average_transit_days FLOAT, 
	average_port_dwell_hours FLOAT, 
	congestion_indicator TEXT, 
	seasonality_notes TEXT, 
	PRIMARY KEY (lane_id)
);

CREATE TABLE sessions (
	id VARCHAR(64) NOT NULL, 
	created_at VARCHAR(40) NOT NULL, 
	PRIMARY KEY (id)
);

CREATE TABLE skus (
	sku_id VARCHAR(80) NOT NULL, 
	sku_description TEXT, 
	product_category TEXT, 
	unit_of_measure TEXT, 
	unit_cost_inr FLOAT, 
	handling_requirement TEXT, 
	temperature_min_c TEXT, 
	temperature_max_c TEXT, 
	compatible_sku_ids TEXT, 
	active_status TEXT, 
	PRIMARY KEY (sku_id)
);

CREATE TABLE suppliers (
	supplier_id VARCHAR(80) NOT NULL, 
	supplier_name TEXT, 
	country TEXT, 
	qualification_status TEXT, 
	average_lead_time_days INTEGER, 
	monthly_capacity_units INTEGER, 
	reliability_score FLOAT, 
	supplied_sku_ids TEXT, 
	PRIMARY KEY (supplier_id)
);

CREATE TABLE budgets (
	budget_id VARCHAR(80) NOT NULL, 
	hub_id VARCHAR(80), 
	planning_period TEXT, 
	currency TEXT, 
	allocated_budget_inr INTEGER, 
	actual_expenditure_inr INTEGER, 
	committed_costs_inr INTEGER, 
	available_budget_inr INTEGER, 
	PRIMARY KEY (budget_id), 
	FOREIGN KEY(hub_id) REFERENCES hubs (hub_id)
);

CREATE TABLE conversations (
	id VARCHAR(64) NOT NULL, 
	session_id VARCHAR(64), 
	title VARCHAR(250), 
	updated_at VARCHAR(40), 
	PRIMARY KEY (id), 
	FOREIGN KEY(session_id) REFERENCES sessions (id)
);

CREATE TABLE disruptions (
	event_id VARCHAR(80) NOT NULL, 
	event_type TEXT, 
	affected_location TEXT, 
	affected_lane_id VARCHAR(80), 
	start_time_utc VARCHAR(100), 
	end_time_utc VARCHAR(100), 
	severity TEXT, 
	source_name TEXT, 
	event_summary TEXT, 
	PRIMARY KEY (event_id), 
	FOREIGN KEY(affected_lane_id) REFERENCES lanes (lane_id)
);

CREATE TABLE freight_rates (
	freight_rate_id VARCHAR(80) NOT NULL, 
	carrier_id VARCHAR(80), 
	lane_id VARCHAR(80), 
	mode TEXT, 
	currency TEXT, 
	base_rate_inr FLOAT, 
	expedite_surcharge_inr FLOAT, 
	demurrage_per_day_inr FLOAT, 
	detention_per_day_inr FLOAT, 
	effective_from TEXT, 
	effective_to TEXT, 
	PRIMARY KEY (freight_rate_id), 
	FOREIGN KEY(carrier_id) REFERENCES carriers (carrier_id), 
	FOREIGN KEY(lane_id) REFERENCES lanes (lane_id)
);

CREATE TABLE inventory (
	inventory_record_id VARCHAR(80) NOT NULL, 
	sku_id VARCHAR(80), 
	hub_id VARCHAR(80), 
	on_hand_quantity INTEGER, 
	reserved_quantity INTEGER, 
	available_quantity INTEGER, 
	safety_stock_quantity INTEGER, 
	daily_consumption_units INTEGER, 
	inventory_as_of_utc VARCHAR(100), 
	PRIMARY KEY (inventory_record_id), 
	FOREIGN KEY(sku_id) REFERENCES skus (sku_id), 
	FOREIGN KEY(hub_id) REFERENCES hubs (hub_id)
);

CREATE TABLE purchase_orders (
	po_id VARCHAR(80) NOT NULL, 
	supplier_id VARCHAR(80), 
	sku_id VARCHAR(80), 
	hub_id VARCHAR(80), 
	quantity INTEGER, 
	order_date_utc VARCHAR(100), 
	expected_delivery_utc VARCHAR(100), 
	order_status TEXT, 
	unit_cost_inr FLOAT, 
	PRIMARY KEY (po_id), 
	FOREIGN KEY(supplier_id) REFERENCES suppliers (supplier_id), 
	FOREIGN KEY(sku_id) REFERENCES skus (sku_id), 
	FOREIGN KEY(hub_id) REFERENCES hubs (hub_id)
);

CREATE TABLE shipments (
	shipment_id VARCHAR(80) NOT NULL, 
	carrier_id VARCHAR(80), 
	lane_id VARCHAR(80), 
	origin TEXT, 
	destination TEXT, 
	mode TEXT, 
	container_or_vehicle_type TEXT, 
	planned_departure_utc VARCHAR(100), 
	planned_arrival_utc VARCHAR(100), 
	actual_arrival_utc VARCHAR(100), 
	sku_id VARCHAR(80), 
	quantity INTEGER, 
	product_category TEXT, 
	handling_requirement TEXT, 
	origin_hub_id VARCHAR(80), 
	destination_hub_id VARCHAR(80), 
	current_status TEXT, 
	PRIMARY KEY (shipment_id), 
	FOREIGN KEY(carrier_id) REFERENCES carriers (carrier_id), 
	FOREIGN KEY(lane_id) REFERENCES lanes (lane_id), 
	FOREIGN KEY(sku_id) REFERENCES skus (sku_id), 
	FOREIGN KEY(origin_hub_id) REFERENCES hubs (hub_id), 
	FOREIGN KEY(destination_hub_id) REFERENCES hubs (hub_id)
);

CREATE TABLE sku_compatibility (
	sku_id VARCHAR(80) NOT NULL, 
	compatible_sku_id VARCHAR(80) NOT NULL, 
	PRIMARY KEY (sku_id, compatible_sku_id), 
	FOREIGN KEY(sku_id) REFERENCES skus (sku_id), 
	FOREIGN KEY(compatible_sku_id) REFERENCES skus (sku_id)
);

CREATE TABLE supplier_skus (
	supplier_id VARCHAR(80) NOT NULL, 
	sku_id VARCHAR(80) NOT NULL, 
	PRIMARY KEY (supplier_id, sku_id), 
	FOREIGN KEY(supplier_id) REFERENCES suppliers (supplier_id), 
	FOREIGN KEY(sku_id) REFERENCES skus (sku_id)
);

CREATE TABLE customs (
	customs_record_id VARCHAR(80) NOT NULL, 
	shipment_id VARCHAR(80), 
	document_status TEXT, 
	clearance_stage TEXT, 
	hold_reason TEXT, 
	regulatory_notes TEXT, 
	last_updated_utc VARCHAR(100), 
	PRIMARY KEY (customs_record_id), 
	FOREIGN KEY(shipment_id) REFERENCES shipments (shipment_id)
);

CREATE TABLE investigations (
	id VARCHAR(64) NOT NULL, 
	thread_id VARCHAR(64), 
	objective TEXT, 
	status VARCHAR(32), 
	created_at VARCHAR(40), 
	report MEDIUMTEXT, 
	trace MEDIUMTEXT, 
	PRIMARY KEY (id), 
	FOREIGN KEY(thread_id) REFERENCES conversations (id)
);

CREATE TABLE messages (
	id VARCHAR(64) NOT NULL, 
	thread_id VARCHAR(64), 
	`role` VARCHAR(16), 
	content MEDIUMTEXT, 
	created_at VARCHAR(40), 
	PRIMARY KEY (id), 
	FOREIGN KEY(thread_id) REFERENCES conversations (id)
);

CREATE TABLE orders (
	order_id VARCHAR(80) NOT NULL, 
	customer_id TEXT, 
	customer_name TEXT, 
	shipment_id VARCHAR(80), 
	sku_id VARCHAR(80), 
	quantity INTEGER, 
	order_date_utc VARCHAR(100), 
	committed_delivery_utc VARCHAR(100), 
	priority TEXT, 
	sla_id TEXT, 
	penalty_clause_inr_per_day INTEGER, 
	order_status TEXT, 
	PRIMARY KEY (order_id), 
	FOREIGN KEY(shipment_id) REFERENCES shipments (shipment_id), 
	FOREIGN KEY(sku_id) REFERENCES skus (sku_id)
);

CREATE TABLE tracking (
	tracking_event_id VARCHAR(80) NOT NULL, 
	shipment_id VARCHAR(80), 
	event_timestamp_utc VARCHAR(100), 
	event_type TEXT, 
	location TEXT, 
	status TEXT, 
	source_system TEXT, 
	source_timezone TEXT, 
	data_quality_status TEXT, 
	PRIMARY KEY (tracking_event_id), 
	FOREIGN KEY(shipment_id) REFERENCES shipments (shipment_id)
);

CREATE TABLE approvals (
	id VARCHAR(64) NOT NULL, 
	investigation_id VARCHAR(64), 
	thread_id VARCHAR(64), 
	status VARCHAR(32), 
	payload TEXT, 
	reviewer VARCHAR(100), 
	reason TEXT, 
	created_at VARCHAR(40), 
	decided_at VARCHAR(40), 
	PRIMARY KEY (id), 
	FOREIGN KEY(investigation_id) REFERENCES investigations (id), 
	FOREIGN KEY(thread_id) REFERENCES conversations (id)
);

CREATE TABLE audit_logs (
	id VARCHAR(64) NOT NULL, 
	investigation_id VARCHAR(64), 
	event VARCHAR(80), 
	detail TEXT, 
	created_at VARCHAR(40), 
	PRIMARY KEY (id), 
	FOREIGN KEY(investigation_id) REFERENCES investigations (id)
);
CREATE INDEX ix_budgets_hub_id ON budgets (hub_id);
CREATE INDEX ix_conversations_session_id ON conversations (session_id);
CREATE INDEX ix_disruptions_affected_lane_id ON disruptions (affected_lane_id);
CREATE INDEX ix_freight_rates_carrier_id ON freight_rates (carrier_id);
CREATE INDEX ix_freight_rates_lane_id ON freight_rates (lane_id);
CREATE INDEX ix_inventory_sku_id ON inventory (sku_id);
CREATE INDEX ix_inventory_hub_id ON inventory (hub_id);
CREATE INDEX ix_purchase_orders_sku_id ON purchase_orders (sku_id);
CREATE INDEX ix_purchase_orders_hub_id ON purchase_orders (hub_id);
CREATE INDEX ix_purchase_orders_supplier_id ON purchase_orders (supplier_id);
CREATE INDEX ix_shipments_origin_hub_id ON shipments (origin_hub_id);
CREATE INDEX ix_shipments_lane_id ON shipments (lane_id);
CREATE INDEX ix_shipments_destination_hub_id ON shipments (destination_hub_id);
CREATE INDEX ix_shipments_sku_id ON shipments (sku_id);
CREATE INDEX ix_shipments_carrier_id ON shipments (carrier_id);
CREATE INDEX ix_customs_shipment_id ON customs (shipment_id);
CREATE INDEX ix_investigations_thread_id ON investigations (thread_id);
CREATE INDEX ix_messages_thread_id ON messages (thread_id);
CREATE INDEX ix_orders_shipment_id ON orders (shipment_id);
CREATE INDEX ix_orders_sku_id ON orders (sku_id);
CREATE INDEX ix_tracking_shipment_id ON tracking (shipment_id);
CREATE INDEX ix_approvals_investigation_id ON approvals (investigation_id);
CREATE INDEX ix_approvals_thread_id ON approvals (thread_id);
CREATE INDEX ix_audit_logs_investigation_id ON audit_logs (investigation_id);