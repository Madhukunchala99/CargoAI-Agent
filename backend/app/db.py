
"""SQLAlchemy schema and allowlisted, parameterized queries.
Runtime uses MySQL.
"""

from sqlalchemy import (
    MetaData, Table, Column, String, Text,
    Float, Integer, ForeignKey, Index, select,
    create_engine, func, insert, update, delete
)

from sqlalchemy.dialects.mysql import MEDIUMTEXT, ENUM
from .config import db_url, RAW, TIMEOUT

import csv
import json

from datetime import datetime, timezone
from functools import lru_cache


metadata = MetaData()


# ==========================================================
# DATASET CONFIGURATION
# ==========================================================

DATASETS = {
    "carriers": "03_carrier_records.csv",
    "lanes": "04_lane_port_records.csv",
    "skus": "09_sku_master.csv",
    "suppliers": "08_supplier_records.csv",
    "shipments": "01_shipment_master.csv",
    "tracking": "02_tracking_events.csv",
    "disruptions": "05_disruption_weather_events.csv",
    "orders": "06_customer_orders_sla.csv",
    "purchase_orders": "07_purchase_orders.csv",
    "inventory": "10_inventory_records.csv",
    "customs": "11_customs_compliance_records.csv",
    "freight_rates": "12_freight_rate_cost_records.csv",
    "budgets": "13_logistics_budgets.csv",
    "knowledge_documents": "14_knowledge_base_index.csv"
}


PKS = dict(zip(DATASETS, [
    "carrier_id",
    "lane_id",
    "sku_id",
    "supplier_id",
    "shipment_id",
    "tracking_event_id",
    "event_id",
    "order_id",
    "po_id",
    "inventory_record_id",
    "customs_record_id",
    "freight_rate_id",
    "budget_id",
    "document_id"
]))


FK = {
    "carrier_id": "carriers.carrier_id",
    "lane_id": "lanes.lane_id",
    "affected_lane_id": "lanes.lane_id",
    "sku_id": "skus.sku_id",
    "supplier_id": "suppliers.supplier_id",
    "shipment_id": "shipments.shipment_id",
    "hub_id": "hubs.hub_id",
    "origin_hub_id": "hubs.hub_id",
    "destination_hub_id": "hubs.hub_id"
}


# ==========================================================
# BUSINESS DATA TABLES
# ==========================================================

hubs = Table(
    "hubs",
    metadata,
    Column("hub_id", String(80), primary_key=True),
    Column("name", String(100))
)


TABLES = {}

with (RAW / "data_dictionary.csv").open(
    encoding="utf-8-sig"
) as f:
    dictionary = list(csv.DictReader(f))


for name, filename in DATASETS.items():

    cols = []

    for d in [
        item for item in dictionary
        if item["dataset_file"] == filename
    ]:

        c = d["column_name"]
        pk = c == PKS[name]
        typ = d["data_type"]

        t = (
            Integer if "int" in typ
            else Float if "float" in typ
            else String(80) if pk or c in FK
            else String(100)
            if c.endswith("_utc") or c.endswith("_date")
            else Text
        )

        fk = (
            [ForeignKey(FK[c])]
            if c in FK and not pk
            else []
        )

        cols.append(
            Column(
                c,
                t,
                *fk,
                primary_key=pk,
                index=bool(fk)
            )
        )

    TABLES[name] = Table(
        name,
        metadata,
        *cols
    )


# ==========================================================
# NORMALIZED RELATIONSHIPS
# ==========================================================

supplier_skus = Table(
    "supplier_skus",
    metadata,
    Column(
        "supplier_id",
        String(80),
        ForeignKey("suppliers.supplier_id"),
        primary_key=True
    ),
    Column(
        "sku_id",
        String(80),
        ForeignKey("skus.sku_id"),
        primary_key=True
    )
)


sku_compatibility = Table(
    "sku_compatibility",
    metadata,
    Column(
        "sku_id",
        String(80),
        ForeignKey("skus.sku_id"),
        primary_key=True
    ),
    Column(
        "compatible_sku_id",
        String(80),
        ForeignKey("skus.sku_id"),
        primary_key=True
    )
)


# ==========================================================
# FIREBASE USER MANAGEMENT
# ==========================================================

users = Table(
    "users",
    metadata,

    Column(
        "uid",
        String(128, collation="utf8mb4_bin"),
        primary_key=True
    ),

    Column("email", String(255)),
    Column("name", String(255)),

    Column(
        "role",
        String(16).with_variant(
            ENUM(
                "admin",
                "manager",
                "analyst",
                "viewer"
            ),
            "mysql"
        ),
        nullable=False,
        server_default="viewer"
    ),

    Column(
        "created_at",
        String(40),
        nullable=False
    ),

    Column("last_login", String(40)),

    mysql_charset="utf8mb4",
    mysql_engine="InnoDB"
)


# ==========================================================
# USER ROLE AUDIT
# ==========================================================

user_role_audit = Table(
    "user_role_audit",
    metadata,

    Column(
        "id",
        String(64),
        primary_key=True
    ),

    Column(
        "actor_uid",
        String(128, collation="utf8mb4_bin"),
        ForeignKey(
            "users.uid",
            name="fk_role_audit_actor"
        ),
        nullable=False
    ),

    Column(
        "target_uid",
        String(128, collation="utf8mb4_bin"),
        ForeignKey(
            "users.uid",
            name="fk_role_audit_target"
        ),
        nullable=False
    ),

    Column(
        "old_role",
        String(16),
        nullable=False
    ),

    Column(
        "new_role",
        String(16),
        nullable=False
    ),

    Column(
        "reason",
        Text,
        nullable=False
    ),

    Column(
        "created_at",
        String(40),
        nullable=False
    ),

    Index(
        "idx_role_actor",
        "actor_uid"
    ),

    Index(
        "idx_role_target",
        "target_uid"
    ),

    Index(
        "idx_role_created",
        "created_at"
    ),

    mysql_charset="utf8mb4",
    mysql_collate="utf8mb4_bin",
    mysql_engine="InnoDB"
)


# ==========================================================
# AUTHENTICATED SESSIONS
# ==========================================================

sessions = Table(
    "sessions",
    metadata,

    Column(
        "id",
        String(64),
        primary_key=True
    ),

    Column(
        "created_at",
        String(40),
        nullable=False
    ),

    Column(
        "user_uid",
        String(128, collation="utf8mb4_bin"),
        ForeignKey(
            "users.uid",
            name="fk_sessions_user"
        ),
        nullable=True,
        index=True
    )
)


# ==========================================================
# CONVERSATIONS
# ==========================================================

conversations = Table(
    "conversations",
    metadata,

    Column(
        "id",
        String(64),
        primary_key=True
    ),

    Column(
        "session_id",
        String(64),
        ForeignKey("sessions.id"),
        index=True
    ),

    Column("title", String(250)),
    Column("updated_at", String(40)),
    Column("pinned", Integer, nullable=False, server_default="0"),
    Column("archived", Integer, nullable=False, server_default="0"),
    Column("deleted_at", String(40))
)


# Access sessions are independent of persistent conversation ownership.
access_sessions = Table("access_sessions", metadata,
    Column("id", String(64), primary_key=True),
    Column("workspace_id", String(64), ForeignKey("sessions.id"), nullable=False, index=True),
    Column("user_uid", String(128, collation="utf8mb4_bin"), ForeignKey("users.uid"), nullable=False, index=True),
    Column("created_at", String(40), nullable=False),
    Column("last_seen", String(40), nullable=False),
    Column("ended_at", String(40)),
    Column("end_reason", String(32)))
invitations = Table("invitations", metadata,
    Column("email", String(255), primary_key=True),
    Column("role", String(16), nullable=False),
    Column("invited_by", String(128, collation="utf8mb4_bin"), ForeignKey("users.uid"), nullable=False),
    Column("created_at", String(40), nullable=False),
    Column("accepted_at", String(40)))

# ==========================================================
# INVESTIGATIONS
# ==========================================================

investigations = Table(
    "investigations",
    metadata,

    Column(
        "id",
        String(64),
        primary_key=True
    ),

    Column(
        "thread_id",
        String(64),
        ForeignKey("conversations.id"),
        index=True
    ),

    Column("objective", Text),
    Column("status", String(32)),
    Column("created_at", String(40)),

    Column(
        "report",
        Text().with_variant(
            MEDIUMTEXT(),
            "mysql"
        )
    ),

    Column(
        "trace",
        Text().with_variant(
            MEDIUMTEXT(),
            "mysql"
        )
    )
)


# ==========================================================
# CHAT MESSAGES
# ==========================================================

messages = Table(
    "messages",
    metadata,

    Column(
        "id",
        String(64),
        primary_key=True
    ),

    Column(
        "thread_id",
        String(64),
        ForeignKey("conversations.id"),
        index=True
    ),

    Column("role", String(16)),

    Column(
        "content",
        Text().with_variant(
            MEDIUMTEXT(),
            "mysql"
        )
    ),

    Column("created_at", String(40))
)


# ==========================================================
# HUMAN APPROVALS
# ==========================================================

approvals = Table(
    "approvals",
    metadata,

    Column(
        "id",
        String(64),
        primary_key=True
    ),

    Column(
        "investigation_id",
        String(64),
        ForeignKey("investigations.id"),
        index=True
    ),

    Column(
        "thread_id",
        String(64),
        ForeignKey("conversations.id"),
        index=True
    ),

    Column("status", String(32)),
    Column("payload", Text),
    Column("reviewer", String(100)),
    Column("reason", Text),
    Column("created_at", String(40)),
    Column("decided_at", String(40)),

    Column(
        "reviewer_uid",
        String(128, collation="utf8mb4_bin"),
        ForeignKey(
            "users.uid",
            name="fk_approvals_reviewer"
        ),
        nullable=True,
        index=True
    )
)


# ==========================================================
# INVESTIGATION AUDIT LOGS
# ==========================================================

audit = Table(
    "audit_logs",
    metadata,

    Column(
        "id",
        String(64),
        primary_key=True
    ),

    Column(
        "investigation_id",
        String(64),
        ForeignKey("investigations.id"),
        index=True
    ),

    Column("event", String(80)),
    Column("detail", Text),
    Column("created_at", String(40))
)


# ==========================================================
# DATABASE ENGINE
# ==========================================================

@lru_cache
def engine():

    return create_engine(
        db_url(),
        pool_pre_ping=True,
        pool_recycle=1800,
        connect_args={
            "connect_timeout": 5,
            "read_timeout": TIMEOUT,
            "write_timeout": TIMEOUT
        }
    )


# ==========================================================
# UTILITY FUNCTIONS
# ==========================================================

def now():

    return datetime.now(
        timezone.utc
    ).isoformat()


def dumps(x):

    return json.dumps(
        x,
        default=str,
        ensure_ascii=False
    )


# ==========================================================
# DATABASE REPOSITORY
# ==========================================================

class Repository:

    def __init__(self, db=None):

        self.engine = (
            db if db is not None
            else engine()
        )

    def rows(
        self,
        name,
        filters=None,
        limit=None
    ):

        t = TABLES.get(name)

        if t is None:
            raise ValueError(
                "Unknown data resource"
            )

        q = select(t)

        for k, v in (filters or {}).items():

            if k not in t.c:
                raise ValueError(
                    "Unknown column"
                )

            q = q.where(
                t.c[k].in_(v)
                if isinstance(v, list)
                else t.c[k] == v
            )

        q = q.order_by(t.c[PKS[name]])

        if limit is not None:
            q = q.limit(limit)

        with self.engine.connect() as c:

            return [
                dict(r)
                for r in c.execute(q).mappings()
            ]

    def supplier_ids(self, sku):

        with self.engine.connect() as c:

            return list(
                c.execute(
                    select(
                        supplier_skus.c.supplier_id
                    ).where(
                        supplier_skus.c.sku_id == sku
                    )
                ).scalars()
            )

    def compatible_ids(self, sku):

        with self.engine.connect() as c:

            return list(
                c.execute(
                    select(
                        sku_compatibility.c.compatible_sku_id
                    ).where(
                        sku_compatibility.c.sku_id == sku
                    )
                ).scalars()
            )
