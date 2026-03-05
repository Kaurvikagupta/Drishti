"""Layer 1: EIA Energy Prices"""
import aiohttp, json
from typing import Dict, Optional
from loguru import logger
from datetime import datetime, timedelta
from backend.config import settings
from backend.database import cache_set, cache_get

async def fetch_energy_prices() -> Dict:
    cached=await cache_get("energy_prices")
    if cached: return json.loads(cached)
    prices={"brent_crude":{"value":None,"unit":"USD/barrel"},
             "natural_gas":{"value":None,"unit":"USD/MMBtu"}}
    try:
        async with aiohttp.ClientSession() as s:
            async with s.get("https://query1.finance.yahoo.com/v8/finance/chart/BZ=F?interval=1d&range=5d",
                timeout=aiohttp.ClientTimeout(total=10)) as r:
                if r.status==200:
                    d=await r.json()
                    meta=d.get("chart",{}).get("result",[{}])[0].get("meta",{})
                    prices["brent_crude"]={"value":meta.get("regularMarketPrice"),
                        "unit":"USD/barrel","date":datetime.utcnow().strftime("%Y-%m-%d"),
                        "name":"Brent Crude"}
            async with s.get("https://query1.finance.yahoo.com/v8/finance/chart/NG=F?interval=1d&range=5d",
                timeout=aiohttp.ClientTimeout(total=10)) as r:
                if r.status==200:
                    d=await r.json()
                    meta=d.get("chart",{}).get("result",[{}])[0].get("meta",{})
                    prices["natural_gas"]={"value":meta.get("regularMarketPrice"),
                        "unit":"USD/MMBtu","date":datetime.utcnow().strftime("%Y-%m-%d")}
    except Exception as e: logger.warning(f"Energy prices:{e}")
    if any(v.get("value") for v in prices.values()):
        await cache_set("energy_prices",json.dumps(prices),ttl=300)
    return prices
