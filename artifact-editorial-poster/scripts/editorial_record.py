"""Read the shared copy format for typesetting and output validation."""

import json
from pathlib import Path


def read_record(path: Path) -> dict:
    record = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(record, dict):
        raise ValueError("Expected a JSON object for the editorial record.")
    if not isinstance(record.get("title"), str) or not record["title"].strip():
        raise ValueError("The title must be a non-empty string.")
    for key in ("subtitle", "body", "source"):
        if key in record and not isinstance(record[key], str):
            raise ValueError(f"The {key} field must be a string.")
    metadata = record.get("metadata", [])
    if isinstance(metadata, str):
        record["metadata"] = [metadata]
    elif not isinstance(metadata, list) or not all(isinstance(item, str) for item in metadata):
        raise ValueError("Metadata must be a string or a list of strings.")
    return record
