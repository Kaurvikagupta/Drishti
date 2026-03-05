"""Layer 11: Climate-Conflict Predictor"""
import aiohttp, json
from typing import Dict, List
from loguru import logger
from datetime import datetime
from backend.database import cache_set, cache_get

NASA_POWER = "https://power.larc.nasa.gov/api/temporal/daily/point"
REGIONS = [
    {"name":"Pakistan","lat":30.3,"lon":69.3,"iso":"PAK"},
    {"name":"Afghanistan","lat":33.9,"lon":67.7,"iso":"AFG"},
    {"name":"Middle East","lat":29.3,"lon":44.5,"iso":"IRQ"},
    {"name":"Bangladesh","lat":23.7,"lon":90.4,"iso":"BGD"},
    {"name":"East Africa","lat":9.0,"lon":38.7,"iso":"ETH"},
    {"name":"Syria","lat":35.0,"lon":38.3,"iso":"SYR"},
]

async def get_drought_risk(region: Dict) -> Dict:
    iso = region["iso"]
    cached = await cache_get(f"climate_{iso}")
    if cached: return json.loads(cached)
    result = {"region":region["name"],"iso":iso,"drought_risk":"low","conflict_risk_pct":0}
    try:
        end = datetime.utcnow(); start = end.replace(year=end.year-3)
        params = {"parameters":"PRECTOTCORR","community":"RE",
            "longitude":region["lon"],"latitude":region["lat"],
            "start":start.strftime("%Y%m%d"),"end":end.strftime("%Y%m%d"),"format":"JSON"}
        async with aiohttp.ClientSession() as s:
            async with s.get(NASA_POWER,params=params,timeout=aiohttp.ClientTimeout(total=30)) as r:
                if r.status == 200:
                    d = await r.json()
                    precip = d.get("properties",{}).get("parameter",{}).get("PRECTOTCORR",{})
                    vals = [v for v in precip.values() if isinstance(v,(int,float)) and v>=0]
                    if vals:
                        recent_avg = sum(vals[-365:])/max(len(vals[-365:]),1)
                        hist_avg = sum(vals)/len(vals)
                        if hist_avg > 0:
                            deficit = (hist_avg-recent_avg)/hist_avg
                            if deficit > 0.3:
                                result.update({"drought_risk":"high","conflict_risk_pct":25})
                            elif deficit > 0.15:
                                result.update({"drought_risk":"medium","conflict_risk_pct":12})
    except Exception as e:
        logger.warning(f"Climate {iso}: {e}")
    await cache_set(f"climate_{iso}", json.dumps(result), ttl=86400)
    return result

async def update_climate_data() -> List[Dict]:
    return [await get_drought_risk(r) for r in REGIONS]
