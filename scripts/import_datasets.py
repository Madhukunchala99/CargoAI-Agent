import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"backend"))
from sqlalchemy import create_engine,text
from app.config import db_url,ROOT
from app.ingest import initialize,export
if __name__=="__main__":
    export()
    db=create_engine(db_url(admin=True))
    report=initialize(db,write_report=True)
    with db.begin() as c:
        for sql in (ROOT/"database/relational_views.sql").read_text().split(";"):
            if sql.strip():c.execute(text(sql))
    print("Imported record counts:",report["imported_counts"])
