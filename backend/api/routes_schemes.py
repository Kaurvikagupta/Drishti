"""API: Scheme Alignment Routes"""
from fastapi import APIRouter
from typing import List, Optional
from backend.layer12_schemes.scheme_mapper import find_affected_schemes
from backend.database import cache_get
import json

router = APIRouter()

@router.get("/")
async def get_schemes():
    import os
    path = os.path.join(os.path.dirname(__file__),"../layer12_schemes/scheme_data.json")
    try:
        with open(path) as f: return json.load(f)
    except: return {"schemes":[]}

@router.get("/vulnerability")
async def get_vulnerability():
    # Get from cache or compute
    cached = await cache_get("scheme_vulnerability")
    if cached: return json.loads(cached)
    
    # Use current hotspot countries as default
    demo = find_affected_schemes(
        countries=["IRN","RUS","CHN","YEM"],
        events=["oil_price_spike","red_sea_crisis","semiconductor_price_surge"],
        commodities=["crude_oil","shipping","semiconductors"]
    )
    return {"vulnerable_schemes": demo, "assessment_time": "2026-03-05T08:00:00"}
