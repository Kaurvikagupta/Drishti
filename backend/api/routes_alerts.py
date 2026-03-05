"""API: Alerts Routes"""
from fastapi import APIRouter, Query
from typing import List, Dict, Optional
from backend.database import get_redis, cache_get
import json
from datetime import datetime

router = APIRouter()

DEMO_ALERTS = [
    {"id":"a001","title":"Iranian forces conduct exercises near Hormuz","level":"HIGH",
     "score":72.3,"ci":"[66.1–78.5]","timestamp":"2026-03-05T08:00:00",
     "why_matters":"India imports 38% crude via Hormuz. Tanker insurance costs rising.",
     "countries":["IRN"],"sector":"Energy","verified":True,"source":"GDELT+NASA"},
    {"id":"a002","title":"Houthi missile attack on Red Sea shipping lane","level":"HIGH",
     "score":68.1,"ci":"[62.0–74.2]","timestamp":"2026-03-05T06:30:00",
     "why_matters":"30% of India-Europe trade routes through Red Sea. Freight costs up 40%.",
     "countries":["YEM"],"sector":"Trade","verified":True,"source":"AIS+GDELT"},
    {"id":"a003","title":"China announces new semiconductor export restrictions","level":"MEDIUM",
     "score":52.0,"ci":"[46.0–58.0]","timestamp":"2026-03-05T04:00:00",
     "why_matters":"Affects PLI Electronics scheme. India's $76,000 Cr semiconductor ambitions at risk.",
     "countries":["CHN"],"sector":"Technology","verified":False,"source":"NewsAPI"},
    {"id":"a004","title":"Pakistan economy receives IMF emergency package","level":"MEDIUM",
     "score":38.5,"ci":"[33.0–44.0]","timestamp":"2026-03-04T22:00:00",
     "why_matters":"Stabilizes Pakistan economy short-term. Reduces immediate conflict risk.",
     "countries":["PAK"],"sector":"Economy","verified":False,"source":"PIB+GDELT"},
    {"id":"a005","title":"Russia announces new India defence deal for Su-57","level":"MEDIUM",
     "score":41.2,"ci":"[36.0–46.4]","timestamp":"2026-03-04T18:00:00",
     "why_matters":"Strengthens India air power. May face western sanctions pressure.",
     "countries":["RUS"],"sector":"Defence","verified":False,"source":"MEA+GDELT"},
]

@router.get("/")
async def get_alerts(level: Optional[str] = None, limit: int = 20) -> List[Dict]:
    redis = get_redis()
    alerts = []
    if redis:
        try:
            raw = await redis.lrange("drishti:alerts:recent", 0, limit-1)
            alerts = [json.loads(r) for r in raw if r]
        except: pass
    if not alerts:
        alerts = DEMO_ALERTS
    if level:
        alerts = [a for a in alerts if a.get("level","").upper() == level.upper()]
    return alerts[:limit]

@router.get("/critical")
async def get_critical() -> List[Dict]:
    return [a for a in DEMO_ALERTS if a["level"] in ("CRITICAL","HIGH")]
