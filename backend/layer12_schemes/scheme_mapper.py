"""Layer 12: Scheme Alignment Layer"""
import json, os
from typing import List, Dict
from loguru import logger

_FILE = os.path.join(os.path.dirname(__file__), "scheme_data.json")
_schemes: List[Dict] = []

def load_schemes():
    global _schemes
    try:
        with open(_FILE) as f:
            _schemes = json.load(f).get("schemes",[])
        logger.info(f"✅ {len(_schemes)} schemes loaded")
    except Exception as e:
        logger.error(f"Schemes error: {e}")

def find_affected_schemes(countries:List[str]=None, events:List[str]=None, commodities:List[str]=None) -> List[Dict]:
    if not _schemes: load_schemes()
    cc = [c.upper()[:3] for c in (countries or [])]
    ev = [e.lower() for e in (events or [])]
    cm = [c.lower() for c in (commodities or [])]
    affected = []
    for s in _schemes:
        score = 0; reasons = []
        tc = [c.upper() for c in s.get("trigger_countries",[])]
        te = [e.lower() for e in s.get("trigger_events",[])]
        tc2 = [c.lower() for c in s.get("trigger_commodities",[])]
        mc = set(cc)&set(tc)
        if mc: score+=len(mc)*2; reasons.append(f"Country: {','.join(mc)}")
        me = set(ev)&set(te)
        if me: score+=len(me)*4; reasons.append(f"Event: {','.join(me)}")
        mc2 = set(cm)&set(tc2)
        if mc2: score+=len(mc2)*3; reasons.append(f"Commodity: {','.join(mc2)}")
        if score > 0:
            outlay = s.get("outlay_crore",0)
            pct = 15 if score>=8 else 8 if score>=5 else 3
            affected.append({
                "scheme_id":s["id"],"scheme_name":s["name"],"ministry":s["ministry"],
                "sector":s["sector"],"outlay_crore":outlay,"impact_score":score,
                "severity":"HIGH" if score>=8 else "MEDIUM" if score>=4 else "LOW",
                "reasons":reasons,"impact_estimate":f"Rs.{outlay*pct//100} Cr potential impact"
            })
    affected.sort(key=lambda x:-x["impact_score"])
    return affected[:5]

load_schemes()
