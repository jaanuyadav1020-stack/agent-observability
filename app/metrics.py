
import hashlib
import json
from pathlib import Path

CACHE_FILE = Path("results/cache.json")

def load_cache():
    if CACHE_FILE.exists():
        return json.loads(CACHE_FILE.read_text())
    return {}

def save_cache(cache):
    CACHE_FILE.parent.mkdir(exist_ok=True)
    CACHE_FILE.write_text(
        json.dumps(cache, indent=2)
    )

def cache_key(question):
    return hashlib.sha256(
        question.strip().lower().encode()
    ).hexdigest()

def get_cached_answer(question):
    cache = load_cache()
    return cache.get(cache_key(question))

def save_cached_answer(question, answer):
    cache = load_cache()
    cache[cache_key(question)] = answer
    save_cache(cache)
