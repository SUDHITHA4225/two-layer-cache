# app/l2_cache.py
import redis

class RedisCache:
    def __init__(self):
        self.client = redis.Redis(host="localhost", port=6379, decode_responses=True)

    def get(self, key):
        return self.client.get(key)

    def set(self, key, value, ttl=60):
        self.client.setex(key, ttl, value)

    def acquire_lock(self, key):
        return self.client.set(f"lock:{key}", "1", nx=True, px=5000)

    def release_lock(self, key):
        self.client.delete(f"lock:{key}")
