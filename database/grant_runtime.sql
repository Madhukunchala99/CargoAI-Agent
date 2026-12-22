-- For local development using the default database/user. Execute as admin AFTER import.
-- Customize cargo_ai and cargo_user if .env uses different values.
-- Create the user separately if not already created. Docker creates it on first init.
REVOKE ALL PRIVILEGES, GRANT OPTION FROM 'cargo_user'@'%';
GRANT SELECT ON cargo_ai.* TO 'cargo_user'@'%';
GRANT INSERT, UPDATE ON cargo_ai.sessions TO 'cargo_user'@'%';
GRANT INSERT, UPDATE ON cargo_ai.conversations TO 'cargo_user'@'%';
GRANT INSERT, UPDATE ON cargo_ai.investigations TO 'cargo_user'@'%';
GRANT INSERT ON cargo_ai.messages TO 'cargo_user'@'%';
GRANT INSERT, UPDATE ON cargo_ai.approvals TO 'cargo_user'@'%';
GRANT INSERT ON cargo_ai.audit_logs TO 'cargo_user'@'%';
