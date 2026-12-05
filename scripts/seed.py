"""Validate the public corpus and upsert stable document IDs into Firestore."""
import hashlib
import json
import os
import re
from pathlib import Path
from google.cloud import firestore

records = json.loads((Path(__file__).resolve().parents[1] / "data/demo/notifications.json").read_text())["records"]
ids = [record["id"] for record in records]
if len(ids) != len(set(ids)):
    raise ValueError("Duplicate IDs")
for record in records:
    text = record["title"] + "\n" + record["body"]
    if re.search(r"https?://|www\.|[\w.+-]+@[\w.-]+\.[a-z]{2,}|(?:Meeting ID|Passcode):\s*\d", text, re.I):
        raise ValueError(f"Review restricted details in {record['id']}")
client = firestore.Client(project=os.environ["GOOGLE_CLOUD_PROJECT"])
batch = client.batch()
for record in records:
    document = {**record, "dataset_version": os.getenv("DATASET_VERSION", "demo-2026-12-05"),
                "content_hash": hashlib.sha256(json.dumps(record, sort_keys=True).encode()).hexdigest()}
    batch.set(client.collection("documents").document(record["id"]), document)
batch.commit()
print(f"Imported {len(records)} records")
