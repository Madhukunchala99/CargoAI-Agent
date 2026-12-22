from sqlalchemy import text, inspect
from backend.app.db import engine


def migrate():
    db = engine()

    with db.begin() as conn:

        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS users (
                uid VARCHAR(128)
                    COLLATE utf8mb4_bin PRIMARY KEY,
                email VARCHAR(255),
                name VARCHAR(255),
                role ENUM(
                    'admin',
                    'manager',
                    'analyst',
                    'viewer'
                ) NOT NULL DEFAULT 'viewer',
                created_at VARCHAR(40) NOT NULL,
                last_login VARCHAR(40)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """))

        print("Users table ready.")

        columns = {
            col["name"]
            for col in inspect(conn).get_columns("sessions")
        }

        if "user_uid" not in columns:
            conn.execute(text("""
                ALTER TABLE sessions
                ADD COLUMN user_uid VARCHAR(128)
                    CHARACTER SET utf8mb4
                    COLLATE utf8mb4_bin NULL,
                ADD INDEX idx_sessions_user_uid (user_uid),
                ADD CONSTRAINT fk_sessions_user
                    FOREIGN KEY (user_uid)
                    REFERENCES users(uid)
            """))

            print("Session ownership column added.")
        else:
            print("Session ownership column already exists.")

        columns = {
            col["name"]
            for col in inspect(conn).get_columns("approvals")
        }

        if "reviewer_uid" not in columns:
            conn.execute(text("""
                ALTER TABLE approvals
                ADD COLUMN reviewer_uid VARCHAR(128)
                    CHARACTER SET utf8mb4
                    COLLATE utf8mb4_bin NULL,
                ADD INDEX idx_approvals_reviewer_uid (reviewer_uid),
                ADD CONSTRAINT fk_approvals_reviewer
                    FOREIGN KEY (reviewer_uid)
                    REFERENCES users(uid)
            """))

            print("Authenticated reviewer column added.")
        else:
            print("Reviewer column already exists.")

    print("Authentication migration completed.")


if __name__ == "__main__":
    migrate()