import os
from pathlib import Path
from functools import lru_cache
from dotenv import load_dotenv
from sqlalchemy import URL

# Project paths
ROOT = Path(__file__).resolve().parents[2]

load_dotenv(ROOT / ".env")

RAW = ROOT / "data/raw"

INDEX = Path(
    os.getenv("FAISS_INDEX_PATH")
    or ROOT / "knowledge_base/vector_index"
)

# Dataset snapshot
SNAPSHOT = os.getenv(
    "SNAPSHOT_UTC",
    "2026-12-08T00:00:00Z"
)

# Agent configuration
STEP_LIMIT = min(
    15,
    max(2, int(os.getenv("MAX_AGENT_STEPS", "8")))
)

RETRIES = min(
    3,
    max(0, int(os.getenv("MAX_TOOL_RETRIES", "2")))
)

TIMEOUT = min(
    90,
    max(5, int(os.getenv("TOOL_TIMEOUT_SECONDS", "35")))
)

# Gemini configuration
MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-2.5-flash"
)

EMBEDDING_MODEL = os.getenv(
    "GEMINI_EMBEDDING_MODEL",
    "models/gemini-embedding-001"
)

# Independent LLM timeout and retry settings
LLM_TIMEOUT = min(
    300,
    max(30, int(os.getenv("LLM_TIMEOUT_SECONDS", "45")))
)

LLM_RETRIES = min(
    5,
    max(1, int(os.getenv("LLM_MAX_RETRIES", "2")))
)


# MySQL connection with optional secure TLS
def db_url(admin=False):

    query = {"charset": "utf8mb4"}

    if os.getenv("MYSQL_SSL", "false").lower() == "true":

        query.update({
            "ssl_ca": os.getenv(
                "MYSQL_SSL_CA",
                "/etc/ssl/certs/ca-certificates.crt"
            ),
            "ssl_check_hostname": "true"
        })

    return URL.create(
        "mysql+pymysql",
        username=(
            os.getenv("MYSQL_ADMIN_USER", "root")
            if admin
            else os.getenv("MYSQL_USER", "cargo_user")
        ),
        password=(
            os.getenv("MYSQL_ADMIN_PASSWORD", "")
            if admin
            else os.getenv("MYSQL_PASSWORD", "")
        ),
        host=os.getenv("MYSQL_HOST", "127.0.0.1"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        database=os.getenv("MYSQL_DATABASE", "cargo_ai"),
        query=query
    )


# Gemini LLM initialization
@lru_cache(maxsize=1)
def model():

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise RuntimeError(
            "Set GOOGLE_API_KEY in .env before chatting."
        )

    from langchain_google_genai import ChatGoogleGenerativeAI

    print(
        f"[Cargo AI] Gemini model: {MODEL}",
        flush=True
    )

    return ChatGoogleGenerativeAI(
        model=MODEL,
        google_api_key=api_key,
        timeout=LLM_TIMEOUT,
        max_retries=LLM_RETRIES
    )