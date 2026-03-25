import json
import logging
import os

log = logging.getLogger(__name__)

DATA_DIR = os.environ.get("DATA_DIR", "/app/data")
OUTPUT_JSON = os.path.join(DATA_DIR, "word_counts.json")


def load_word_counts() -> dict[str, int]:
    try:
        with open(OUTPUT_JSON, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_word_counts(counts: dict[str, int]) -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    tmp_path = OUTPUT_JSON + ".tmp"
    sorted_counts = dict(sorted(counts.items(), key=lambda x: x[1], reverse=True))
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(sorted_counts, f, indent=2)
    os.replace(tmp_path, OUTPUT_JSON)
    log.debug(f"Saved {len(counts)} words to {OUTPUT_JSON}")
