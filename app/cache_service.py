# app/cache_service.py
import time
from app.oracle import fetch_from_oracle

def get_data(key, bypass_cache, l1, l2, metrics):
    if bypass_cache:
        return fetch_from_oracle(key)

    # L1
    val = l1.get(key)
    if val:
        metrics["l1_hits"] += 1
        return val

    # L2
    val = l2.get(key)
    if val:
        metrics["l2_hits"] += 1
        l1.put(key, val)
        return val

    metrics["cache_misses"] += 1

    # Stampede protection
    if l2.acquire_lock(key):
        try:
            val = fetch_from_oracle(key)
            l2.set(key, val)
            l1.put(key, val)
            return val
        finally:
            l2.release_lock(key)
    else:
        metrics["stampedes_prevented"] += 1
        time.sleep(0.1)
        return l2.get(key)
