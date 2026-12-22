-- Read-only projections of the existing one-SKU-per-shipment/order/PO sources.
-- No artificial split quantities or port country inferred.
CREATE OR REPLACE VIEW shipment_items AS
SELECT shipment_id AS shipment_item_id, shipment_id, sku_id, quantity FROM shipments;
CREATE OR REPLACE VIEW order_items AS
SELECT order_id AS order_item_id, order_id, sku_id, quantity FROM orders;
CREATE OR REPLACE VIEW order_shipments AS
SELECT order_id AS order_shipment_id, order_id, shipment_id, quantity AS order_quantity FROM orders;
CREATE OR REPLACE VIEW purchase_order_items AS
SELECT po_id AS po_item_id, po_id, sku_id, quantity FROM purchase_orders;
CREATE OR REPLACE VIEW lane_disruptions AS
SELECT event_id AS lane_disruption_id, affected_lane_id AS lane_id, event_id AS disruption_id FROM disruptions;
CREATE OR REPLACE VIEW port_or_hub_locations AS
SELECT DISTINCT origin_port_or_hub AS location_name FROM lanes
UNION SELECT DISTINCT destination_port_or_hub FROM lanes;
