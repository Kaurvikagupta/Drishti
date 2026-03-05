"""Layer 1: WorldMonitor Integration"""
import aiohttp, asyncio, feedparser
from typing import List, Dict
from loguru import logger
from backend.config import settings

WM_FEEDS={
    "geopolitics":settings.worldmonitor_base,
    "tech":settings.worldmonitor_tech,
    "finance":settings.worldmonitor_finance,
    "happy":settings.worldmonitor_happy
}
SECTOR_MAP={"geopolitics":"geopolitics","tech":"technology","finance":"economics","happy":"society"}
BOOST_MAP={"geopolitics":1.5,"tech":1.2,"finance":1.3,"happy":0.8}

async def fetch_wm_feed(cat:str,base:str) -> List[Dict]:
    for path in ["/feed","/rss","/feed.xml","/rss.xml"]:
        try:
            async with aiohttp.ClientSession() as s:
                async with s.get(f"{base}{path}",timeout=aiohttp.ClientTimeout(total=8),
                    headers={"User-Agent":"DRISHTI/5.3"}) as r:
                    if r.status==200:
                        feed=feedparser.parse(await r.text())
                        if not feed.entries: continue
                        return [{"id":f"wm_{cat}_{abs(hash(e.get(chr(108)+chr(105)+chr(110)+chr(107),'')))}%999999",
                            "source":f"worldmonitor_{cat}","title":e.get("title",""),
                            "text":e.get("summary",""),"url":e.get("link",""),
                            "timestamp":e.get("published",""),"domain":"worldmonitor.app",
                            "sector":SECTOR_MAP.get(cat,"general"),
                            "india_relevance_boost":BOOST_MAP.get(cat,1.0),
                            "is_worldmonitor":True,"source_category":cat,"tone":0.0}
                            for e in feed.entries[:15]]
        except: continue
    return []

async def fetch_all_worldmonitor() -> List[Dict]:
    tasks=[fetch_wm_feed(c,u) for c,u in WM_FEEDS.items()]
    results=await asyncio.gather(*tasks,return_exceptions=True)
    out=[]
    for r in results:
        if isinstance(r,list): out.extend(r)
    logger.info(f"WorldMonitor: {len(out)} items"); return out
