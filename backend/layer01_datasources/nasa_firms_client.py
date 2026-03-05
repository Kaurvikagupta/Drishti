"""Layer 1: NASA FIRMS Thermal Anomalies"""
import aiohttp, csv, io
from typing import List, Dict, Optional
from loguru import logger
from backend.config import settings

REGIONS={"india":"67,8,98,36","middle_east":"35,10,62,38",
          "ukraine":"22,44,40,52","red_sea":"31,11,45,28"}

async def fetch_thermal_anomalies(region:str="india") -> List[Dict]:
    bbox=REGIONS.get(region,REGIONS["india"])
    url=f"https://firms.modaps.eosdis.nasa.gov/data/active_fire/suomi-npp-viirs-c2/csv/SUOMI_VIIRS_C2_Global_24h.csv"
    try:
        async with aiohttp.ClientSession() as s:
            async with s.get(url,timeout=aiohttp.ClientTimeout(total=30)) as r:
                if r.status!=200: return []
                content=await r.text()
                parts=bbox.split(","); lon_min,lat_min,lon_max,lat_max=map(float,parts)
                out=[]
                reader=csv.DictReader(io.StringIO(content))
                for row in reader:
                    try:
                        lat,lon=float(row.get("latitude",0)),float(row.get("longitude",0))
                        if lon_min<=lon<=lon_max and lat_min<=lat<=lat_max:
                            out.append({"latitude":lat,"longitude":lon,
                                "brightness":float(row.get("bright_ti4",row.get("brightness",0)) or 0),
                                "date":row.get("acq_date",""),"confidence":row.get("confidence",""),
                                "source":"nasa_firms"})
                    except: pass
                return out
    except Exception as e: logger.warning(f"FIRMS:{e}"); return []

async def verify_location(lat:float,lon:float) -> Dict:
    anomalies=await fetch_thermal_anomalies()
    near=[a for a in anomalies if abs(a["latitude"]-lat)<0.5 and abs(a["longitude"]-lon)<0.5]
    return {"verified":len(near)>0,"count":len(near),
            "confidence":"high" if len(near)>3 else "low"}
