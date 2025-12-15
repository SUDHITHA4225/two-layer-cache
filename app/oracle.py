# app/oracle.py
import time

def fetch_from_oracle(key: str) -> str:
    time.sleep(2)  # simulate slow DB/API
    return f"value_for_{key}"
