"""Non-destructive bootstrap/migration. Run once per installation; safe to repeat."""
from sqlalchemy import inspect, text, select, func
from backend.app.db import metadata, engine, TABLES
from backend.app.ingest import initialize
from scripts.migrate_auth import migrate
from scripts.migrate_user_management import main as migrate_audit

def main():
    db=engine()
    metadata.create_all(db)
    migrate()
    migrate_audit()
    with db.begin() as c:
        columns={x["name"] for x in inspect(c).get_columns("conversations")}
        for name,definition in [("pinned","INTEGER NOT NULL DEFAULT 0"),("archived","INTEGER NOT NULL DEFAULT 0"),("deleted_at","VARCHAR(40) NULL")]:
            if name not in columns:
                c.execute(text(f"ALTER TABLE conversations ADD COLUMN {name} {definition}"))
        counts={name:c.scalar(select(func.count()).select_from(t)) for name,t in TABLES.items()}
    if not any(counts.values()):
        print("Empty business database; importing supplied datasets.")
        initialize(db,write_report=True)
    elif not all(counts.values()):
        raise RuntimeError("Partial business database detected. Import not attempted; inspect existing data.")
    else: print("Existing business data preserved:",counts)
    print("Cargo AI 2.0 database is ready.")
if __name__=="__main__": main()
