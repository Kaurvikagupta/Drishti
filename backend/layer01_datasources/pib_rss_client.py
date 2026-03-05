"""Layer 1: India Govt RSS + NewsAPI"""
import aiohttp, asyncio, feedparser
from typing import List, Dict
from loguru import logger
from datetime import datetime
from backend.config import settings

PIB_FEEDS = {
    "pib_main":"https://pib.gov.in/RssMain.aspx?ModId=6&Lang=1&Regid=3",
    "mea":"https://www.mea.gov.in/rss/pressreleases.xml",
    "pib_defence":"https://pib.gov.in/RssMain.aspx?ModId=6&Lang=1&Regid=17",
}
GLOBAL_FEEDS = {
    "the_hindu":"https://www.thehindu.com/news/international/feeder/default.rss",
    "aljazeera":"https://www.aljazeera.com/xml/rss/all.xml",
    "bbc_world":"https://feeds.bbci.co.uk/news/world/rss.xml",
}

async def fetch_rss(name:str, url:str) -> List[Dict]:
    try:
        async with aiohttp.ClientSession() as s:
            async with s.get(url,timeout=aiohttp.ClientTimeout(total=10),
                headers={"User-Agent":"DRISHTI/5.3"}) as r:
                if r.status!=200: return []
                feed=feedparser.parse(await r.text())
                return [{"id":f"rss_{name}_{abs(hash(e.get(chr(108)+chr(105)+chr(110)+chr(107),'')))}%999999",
                    "source":f"rss_{name}","title":e.get("title",""),
                    "text":e.get("summary",""),"url":e.get("link",""),
                    "timestamp":e.get("published",datetime.utcnow().isoformat()),
                    "domain":name,"language":"en",
                    "is_official":name in PIB_FEEDS,"tone":0.0}
                    for e in feed.entries[:15]]
    except Exception as e: logger.warning(f"RSS {name}:{e}"); return []

async def fetch_india_govt_news() -> List[Dict]:
    tasks=[fetch_rss(n,u) for n,u in PIB_FEEDS.items()]
    results=await asyncio.gather(*tasks,return_exceptions=True)
    out=[]
    for r in results:
        if isinstance(r,list): out.extend(r)
    return out

async def fetch_global_news() -> List[Dict]:
    tasks=[fetch_rss(n,u) for n,u in GLOBAL_FEEDS.items()]
    results=await asyncio.gather(*tasks,return_exceptions=True)
    out=[]
    for r in results:
        if isinstance(r,list): out.extend(r)
    return out
