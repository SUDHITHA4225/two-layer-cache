# app/main.py
from fastapi import FastAPI

from app.l1_cache import LRUCache
from app.l2_cache import RedisCache
from app.cache_service import get_data
from app.metrics import metrics


#from fastapi import FastAPI
#from l1_cache import LRUCache
#from l2_cache import RedisCache
#from cache_service import get_data
#from metrics import metrics

app = FastAPI()

l1 = LRUCache(capacity=100, metrics=metrics)
l2 = RedisCache()

@app.get("/data/{key}")
def fetch_data(key: str, bypass_cache: bool = False):
    value = get_data(key, bypass_cache, l1, l2, metrics)
    return {"key": key, "value": value}

@app.get("/metrics")
def get_metrics():
    return metrics
