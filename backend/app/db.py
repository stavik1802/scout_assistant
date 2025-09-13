# backend/app/db.py

import os
import time
from pymongo import MongoClient, DESCENDING
from dotenv import load_dotenv

# Load .env from project root (e.g., /backend/.env)
load_dotenv()

_client = None


def _client_or_create():
    global _client
    if _client is None:
        uri = os.getenv("MONGODB_URI")
        if not uri:
            raise RuntimeError("MONGODB_URI env var is missing")

        # --- DEBUG PRINT (mask password if present) ---
        safe_uri = uri
        # try to mask user:pass portion
        if "@" in uri and "://" in uri:
            prefix, rest = uri.split("://", 1)
            if ":" in rest and "@" in rest:
                userpass, hostpart = rest.split("@", 1)
                if ":" in userpass:
                    user, _ = userpass.split(":", 1)
                    safe_uri = f"{prefix}://{user}:***@{hostpart}"
        print("DEBUG MONGODB_URI:", safe_uri)

        # Create client
        _client = MongoClient(uri, serverSelectionTimeoutMS=8000)

        # Force a ping to check connectivity early
        try:
            _client.admin.command("ping")
            print("DEBUG: MongoDB connection successful ✅")
        except Exception as e:
            print("DEBUG: MongoDB connection failed ❌:", e)
            raise

    return _client


def save_run(doc: dict):
    cli = _client_or_create()
    db = cli[os.getenv("DB_NAME", "scoutdb")]
    col = db[os.getenv("COLLECTION", "runs")]
    col.create_index([("created_at", DESCENDING)], background=True)
    doc["created_at"] = doc.get("meta", {}).get("created_at", time.time())
    inserted = col.insert_one(doc)
    return str(inserted.inserted_id)
