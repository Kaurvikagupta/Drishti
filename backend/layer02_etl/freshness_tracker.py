"""Layer 2: Data Freshness Tracker"""
import json
from datetime import datetime
from typing import Dict
from backend.database import cache_set, cache_get

SOURCES = {
    "gdelt":{"min":15,"label":"GDELT Events","icon":"📰"},
    "pib_rss":{"min":15,"label":"India Govt News","icon":"🏛️"},
    "worldmonitor":{"min":15,"label":"WorldMonitor","icon":"🌐"},
    "eia_energy":{"min":15,"label":"Energy Prices","icon":"⚡"},
    "nasa_firms":{"min":180,"label":"NASA Thermal","icon":"🛰️"},
    "nasa_power":{"min":1440,"label":"Climate Data","icon":"🌦️"},
    "marinetraffic":{"min":15,"label":"AIS Ships","icon":"🚢"},
    "markets":{"min":15,"label":"Market Data","icon":"📈"},
}

async def update_freshness(source: str, count: int):
    await cache_set(f"drishti:fresh:{source}",
        json.dumps({"last":datetime.utcnow().isoformat(),"count":count}), ttl=86400)

async def get_panel() -> Dict:
    panel = {}
    for src, cfg in SOURCES.items():
        raw = await cache_get(f"drishti:fresh:{src}")
        if raw:
            d = json.loads(raw)
            mins = int((datetime.utcnow() - datetime.fromisoformat(d["last"])).total_seconds()/60)
            delay = f"{mins}min" if mins<60 else (f"{mins//60}h" if mins<1440 else "1d+")
            status = "live" if mins<=cfg["min"] else ("delayed" if mins<=cfg["min"]*2 else "stale")
            color = {"live":"#00ff88","delayed":"#ffaa00","stale":"#ff4444"}[status]
            panel[src] = {"label":cfg["label"],"icon":cfg["icon"],"delay":delay,
                "status":status,"color":color,"count":d.get("count",0)}
        else:
            panel[src] = {"label":cfg["label"],"icon":cfg["icon"],"delay":"Never",
                "status":"offline","color":"#666","count":0}
    return panel
