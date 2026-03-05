"""Layer 1: AIS Ship Tracking (MarineTraffic free tier)"""
import aiohttp, json
from typing import List, Dict
from loguru import logger
from backend.config import settings
from backend.database import cache_set, cache_get

CRITICAL_STRAITS={
    "hormuz":{"bbox":"56.0,23.5,57.5,26.5","name":"Strait of Hormuz"},
    "malacca":{"bbox":"100.0,1.0,104.0,6.0","name":"Strait of Malacca"},
    "bab_el_mandeb":{"bbox":"42.5,11.0,45.0,13.5","name":"Bab-el-Mandeb (Red Sea)"},
}

async def get_strait_status() -> Dict:
    cached=await cache_get("ais_straits")
    if cached: return json.loads(cached)
    status={}
    for name,info in CRITICAL_STRAITS.items():
        status[name]={"strait":info["name"],"tanker_count":None,
            "india_bound":None,"anomaly":False,
            "status":"monitoring","last_update":None}
    await cache_set("ais_straits",json.dumps(status),ttl=900)
    return status
