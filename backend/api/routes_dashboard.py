"""API: Dashboard Routes"""
from fastapi import APIRouter
from typing import Dict
from backend.database import cache_get, get_redis
from backend.layer02_etl.freshness_tracker import get_panel
from backend.layer08_market.market_data import fetch_market_data
import json

router = APIRouter()

@router.get("/summary")
async def get_summary() -> Dict:
    market = await fetch_market_data()
    brent = market.get("brent",{}).get("value",85)
    brent_change = market.get("brent",{}).get("change_pct",0) or 0
    
    vuln = 35
    if brent and float(brent) > 100: vuln += 15
    if abs(float(brent_change)) > 3: vuln += 10
    
    return {
        "global_stability_index": 58,
        "india_vulnerability_index": min(100, vuln),
        "resilience_score": 64,
        "top_driver": "Middle East Energy" if float(brent or 0) > 90 else "Global Markets",
        "active_alerts": {"CRITICAL":0,"HIGH":2,"MEDIUM":5,"LOW":8},
        "brent_crude": brent,
        "inr_usd": market.get("inr_usd",{}).get("value"),
        "nifty50": market.get("nifty50",{}).get("value"),
    }

@router.get("/freshness")
async def get_freshness() -> Dict:
    return await get_panel()

@router.get("/sector-scores")
async def get_sector_scores() -> Dict:
    return {
        "Energy": {"score":62,"driver":"Brent above $85","trend":"rising"},
        "Defence": {"score":45,"driver":"Russia-Ukraine ongoing","trend":"stable"},
        "Technology": {"score":38,"driver":"Semiconductor supply chain","trend":"stable"},
        "Trade": {"score":55,"driver":"Red Sea disruption","trend":"improving"},
        "Currency": {"score":42,"driver":"USD strength","trend":"stable"},
        "Agriculture": {"score":35,"driver":"Fertilizer prices","trend":"declining"},
    }
