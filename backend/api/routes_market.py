"""API: Market Data Routes"""
from fastapi import APIRouter
from backend.layer08_market.market_data import fetch_market_data
from backend.layer01_datasources.eia_client import fetch_energy_prices

router = APIRouter()

@router.get("/")
async def get_market():
    market = await fetch_market_data()
    energy = await fetch_energy_prices()
    return {"market": market, "energy": energy,
            "india_impact": _assess_india_impact(market, energy)}

def _assess_india_impact(market, energy):
    brent = (energy.get("brent_crude",{}) or {}).get("value") or             (market.get("brent",{}) or {}).get("value") or 85
    try: brent = float(brent)
    except: brent = 85
    
    if brent > 110: oil_impact = "CRITICAL — Current account severely stressed"
    elif brent > 95: oil_impact = "HIGH — Import bill elevated, INR pressure"
    elif brent > 80: oil_impact = "MEDIUM — Manageable but monitoring"
    else: oil_impact = "LOW — Favorable for India"
    
    return {"brent_crude_impact": oil_impact,
            "current_brent": brent,
            "india_oil_import_bn_monthly": round(brent*4.5/1000,1)}
