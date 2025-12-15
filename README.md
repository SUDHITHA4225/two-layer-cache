#  Two-Layer Cache System with LRU, Redis & Stampede Protection

A high-performance two-layer caching service designed to protect a slow backend data source.  
This project demonstrates real-world backend engineering concepts such as **custom LRU caching**, **Redis-based shared cache**, **cache stampede protection using distributed locks**, and **real-time performance monitoring**.

---

##  Objective

The objective of this project is to reduce application latency and improve resilience by implementing a **two-layer cache architecture**:

- **L1 Cache**: In-memory cache with a **custom Least Recently Used (LRU)** eviction policy  
- **L2 Cache**: Shared Redis cache with TTL  
- **Oracle**: Simulated slow data source representing a database or external API  

The system ensures that **only one request fetches data from the Oracle during cache misses**, preventing cache stampedes.

---

##  Architecture Overview
Client
|
L1 Cache (In-Memory, LRU)
|
L2 Cache (Redis with TTL)
|
Oracle (Slow Data Source)

### Design Highlights
- L1 cache implemented using **Hash Map + Doubly Linked List** for O(1) operations
- Redis used for:
  - Shared cache
  - Distributed locking
- Metrics exposed for observability and debugging

---
## ⚙️ Tech Stack

- **Language**: Python  
- **Framework**: FastAPI  
- **L2 Cache**: Redis  
- **Server**: Uvicorn  
- **Containerization**: Docker (Redis)

---
## 📂 Project Structure

two-layer-cache/
│
├── app/
│ ├── init.py
│ ├── main.py # FastAPI app & routes
│ ├── l1_cache.py # Custom LRU cache implementation
│ ├── l2_cache.py # Redis cache + distributed lock
│ ├── oracle.py # Simulated slow data source
│ ├── cache_service.py # Cache orchestration logic
│ ├── metrics.py # Metrics tracking
│
├── screenshots/ # Demo screenshots
│
├── docker-compose.yml # Redis setup
├── requirements.txt
└── README.md

---

## 🚀 Setup & Run Instructions

1)Clone Repository
```bash
git clone https://github.com/<your-username>/two-layer-cache.git
cd two-layer-cache
2️) Install Dependencies
pip install -r requirements.txt
3️) Start Redis
docker-compose up -d

Redis runs on:
localhost:6379

4️)Start the Application
python -m uvicorn app.main:app

Application runs at:
http://127.0.0.1:8000

API Endpoints
Get Data
GET /data/{key}

Example:
curl http://127.0.0.1:8000/data/test
 Bypass Cache (Debug Mode)
GET /data/{key}?bypass_cache=true

Example:
curl "http://127.0.0.1:8000/data/test?bypass_cache=true"
Metrics
GET /metrics

Example response:

{
  "l1_hits": 2,
  "l2_hits": 0,
  "cache_misses": 7,
  "stampedes_prevented": 4,
  "l1_evictions": 1
}
Metrics Explanation
Metric	Description
l1_hits	Requests served directly from L1 cache
l2_hits	Requests served from Redis
cache_misses	Requests that reached the Oracle
stampedes_prevented	Concurrent requests blocked by Redis lock
l1_evictions	Items evicted due to LRU policy
🧪 Demonstration Screenshots
🔸 Cache Miss (Oracle Fetch)
screenshots/cache-miss-oracle.png


Initial request results in a cache miss and fetches data from the slow Oracle.

* Cache Hit (L1)
screenshots/cache-hit-l1.png
Subsequent requests are served directly from the in-memory L1 cache.

* Metrics Overview
screenshots/metrics-initial.png
Metrics after normal and concurrent requests.

* LRU Eviction Proof
screenshots/lru-eviction.png
Custom LRU eviction triggered when L1 cache exceeded its capacity.

* Cache Stampede Prevention
screenshots/stampede-prevention.png
Redis distributed lock prevented multiple concurrent Oracle calls.

Expected Outcomes Achieved:
 Two-layer cache lookup (L1 → L2 → Oracle)
 Custom LRU eviction without external libraries
 Redis TTL enforcement
 Cache stampede prevention
 Real-time metrics reporting
 Cache bypass support

## Conclusion
This project demonstrates how production-grade caching systems are built to improve performance, scalability, and reliability.
It showcases practical backend engineering skills including caching strategies, concurrency control, and observability.

