"""Layer 1: GDELT — No API key needed"""
import aiohttp, asyncio
from typing import List, Dict
from loguru import logger

GDELT_URL = "https://api.gdeltproject.org/api/v2/doc/doc"
INDIA_Q = ["India geopolitics","India China border","Strait Hormuz India","India Pakistan","Indian Ocean"]
HOTSPOT_Q = ["Ukraine Russia war","Gaza Israel","Taiwan China military","Red Sea Houthi","Iran sanctions"]

async def fetch_gdelt(query:str, timespan:str="1h", n:int=30) -> List[Dict]:
    params={"query":query,"mode":"artlist","maxrecords":n,"timespan":timespan,"format":"json","sort":"DateDesc"}
    try:
        async with aiohttp.ClientSession() as s:
            async with s.get(GDELT_URL,params=params,timeout=aiohttp.ClientTimeout(total=20)) as r:
                if r.status!=200: return []
                data=await r.json(content_type=None)
                return [{"id":f"gdelt_{abs(hash(a.get(chr(117)+chr(114)+chr(108),'')))}%999999",
                    "source":"gdelt","title":a.get("title",""),"url":a.get("url",""),
                    "domain":a.get("domain",""),"timestamp":a.get("seendate",""),
                    "tone":float(a.get("tone",0) or 0),"language":a.get("language","en"),
                    "country":a.get("sourcecountry",""),"text":a.get("title","")}
                    for a in data.get("articles",[])]
    except Exception as e: logger.warning(f"GDELT:{e}"); return []

async def fetch_india_events() -> List[Dict]:
    out=[]
    for q in INDIA_Q[:3]: out.extend(await fetch_gdelt(q)); await asyncio.sleep(0.3)
    seen=set(); res=[]
    for e in out:
        if e["url"] not in seen: seen.add(e["url"]); res.append(e)
    return res

async def fetch_hotspot_events() -> List[Dict]:
    out=[]
    for q in HOTSPOT_Q[:3]: out.extend(await fetch_gdelt(q,"2h",20)); await asyncio.sleep(0.3)
    return out
