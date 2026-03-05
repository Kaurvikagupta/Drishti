"""Layer 8: Market Data + Correlation Engine"""
import aiohttp, json
from datetime import datetime
from typing import Dict
from loguru import logger
from backend.database import cache_set, cache_get

TICKERS = {"nifty50":"^NSEI","brent":"BZ=F","inr_usd":"INR=X","gold":"GC=F","natural_gas":"NG=F"}

async def fetch_market_data() -> Dict:
    cached = await cache_get("market_data")
    if cached: return json.loads(cached)
    data = {}
    try:
        async with aiohttp.ClientSession() as s:
            for key, ticker in TICKERS.items():
                try:
                    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?interval=1d&range=5d"
                    async with s.get(url, timeout=aiohttp.ClientTimeout(total=8)) as r:
                        if r.status == 200:
                            d = await r.json()
                            meta = d.get("chart",{}).get("result",[{}])[0].get("meta",{})
                            data[key] = {"value": meta.get("regularMarketPrice"),
                                "change_pct": meta.get("regularMarketChangePercent"),
                                "currency": meta.get("currency",""),
                                "updated": datetime.utcnow().isoformat()}
                except: pass
    except Exception as e:
        logger.warning(f"Market fetch: {e}")
    if data: await cache_set("market_data", json.dumps(data), ttl=300)
    return data

def market_reaction_multiplier(brent_change_pct: float = 0.0) -> float:
    if abs(brent_change_pct) > 5: return 1.4
    if abs(brent_change_pct) > 2: return 1.2
    return 1.0
