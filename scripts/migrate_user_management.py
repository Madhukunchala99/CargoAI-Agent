
from sqlalchemy import text, inspect
from backend.app.db import engine


def main():

    db = engine()

    with db.begin() as conn:

        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS user_role_audit (
                id VARCHAR(64) PRIMARY KEY,

                actor_uid VARCHAR(128)
                    COLLATE utf8mb4_bin NOT NULL,

                target_uid VARCHAR(128)
                    COLLATE utf8mb4_bin NOT NULL,

                old_role VARCHAR(16) NOT NULL,

                new_role VARCHAR(16) NOT NULL,

                reason TEXT NOT NULL,

                created_at VARCHAR(40) NOT NULL,

                INDEX idx_role_actor (actor_uid),
                INDEX idx_role_target (target_uid),
                INDEX idx_role_created (created_at),

                CONSTRAINT fk_role_audit_actor
                    FOREIGN KEY (actor_uid)
                    REFERENCES users(uid),

                CONSTRAINT fk_role_audit_target
                    FOREIGN KEY (target_uid)
                    REFERENCES users(uid)

            ) ENGINE=InnoDB
              DEFAULT CHARSET=utf8mb4
              COLLATE=utf8mb4_bin
        """))

    inspector = inspect(db)

    if not inspector.has_table("user_role_audit"):
        raise RuntimeError("Audit table creation failed.")

    print("User management audit table created successfully.")
    print("Existing users and business records preserved.")

    print("\nAudit table columns:")

    for column in inspector.get_columns("user_role_audit"):
        print("-", column["name"])

    print("\nUser management migration completed.")


if __name__ == "__main__":
    main()
