import json
import os
from config import SEEN_IDS_FILE, SUBSCRIBERS_FILE, DATA_DIR

# Убедимся, что папка data существует
os.makedirs(DATA_DIR, exist_ok=True)

def _load_json(filepath: str) -> list:
    if not os.path.exists(filepath):
        return []
    with open(filepath, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def _save_json(filepath: str, data: list):
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

# --- Работа с ID объявлений ---
def load_seen_ids() -> set:
    return set(_load_json(SEEN_IDS_FILE))

def save_seen_id(ad_id: str):
    ids = _load_json(SEEN_IDS_FILE)
    if ad_id not in ids:
        ids.append(ad_id)
        _save_json(SEEN_IDS_FILE, ids)

# --- Работа с подписчиками ---
def load_subscribers() -> set:
    return set(_load_json(SUBSCRIBERS_FILE))

def add_subscriber(user_id: int):
    subs = _load_json(SUBSCRIBERS_FILE)
    if user_id not in subs:
        subs.append(user_id)
        _save_json(SUBSCRIBERS_FILE, subs)