"""Layer 6: India Impact Scoring Formula v5.3 — DRISHTI"""
import math, numpy as np
from datetime import datetime
from typing import Dict, List, Optional, Tuple

ALPHA, BETA, GAMMA, DELTA, EPSILON = 0.30, 0.25, 0.25, 0.10, 0.10
LAMBDA = 0.05

TRADE_SHARE = {
    "USA":0.112,"CHN":0.105,"ARE":0.065,"SAU":0.045,"RUS":0.042,"IRQ":0.038,
    "SGP":0.035,"HKG":0.033,"KWT":0.028,"AUS":0.025,"GBR":0.024,"DEU":0.022,
    "JPN":0.020,"KOR":0.019,"PAK":0.010,"BGD":0.012,"IRN":0.008,"ISR":0.008,
    "UKR":0.006,"ZAF":0.012,"BRA":0.012,"NLD":0.020,"FRA":0.018,"ITA":0.015,
}

def event_severity(tone:float, mentions:int=1, cameo:str="") -> float:
    w = {"14":2.0,"15":2.5,"17":3.0,"18":3.5,"19":4.0,"20":5.0,"13":1.5}.get(cameo[:2] if cameo else "", 1.0)
    m = math.log(1+mentions)/math.log(101)
    return min(10.0, abs(tone)*m*w)

def corroboration(sources:List[Dict]) -> float:
    if not sources: return 0.5
    base = sum(s.get("credibility",0.5) for s in sources)/len(sources)
    domains = set(s.get("domain","") for s in sources if s.get("domain"))
    indep = math.log(1+len(domains))/math.log(11)
    langs = set(s.get("language","en") for s in sources)
    return max(0.5, min(1.5, base*indep*min(1.5, 0.8+0.1*len(langs))))

def temporal_decay(ts:str) -> float:
    try:
        dt = datetime.fromisoformat(ts.replace("Z",""))
        hrs = (datetime.utcnow()-dt).total_seconds()/3600
        return math.exp(-LAMBDA*hrs)
    except: return 0.8

def trade_exposure(countries:List[str]) -> float:
    return min(1.0, sum(TRADE_SHARE.get(c.upper()[:3], 0.005) for c in countries))

def proximity(lat:Optional[float], lon:Optional[float]) -> float:
    if lat is None or lon is None: return 0.5
    R = 6371
    dlat, dlon = math.radians(lat-20.5937), math.radians(lon-78.9629)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(20.5937))*math.cos(math.radians(lat))*math.sin(dlon/2)**2
    return 1.0/math.log(2*R*math.asin(math.sqrt(max(0,a)))+math.e)

def ddi_multiplier(depth:int) -> float:
    return {0:0.8, 1:1.0, 2:1.2, 3:1.4}.get(depth, 1.8)

def resilience_factor(forex:float=0.7, spr:int=90, trade_div:float=0.6, def_div:float=0.5) -> float:
    return 0.5 + (0.35*forex + 0.30*min(1.0,spr/90) + 0.20*trade_div + 0.15*def_div)

def bootstrap_ci(score:float, n:int=300) -> Tuple[float,float,float]:
    np.random.seed(42)
    s = np.clip(np.random.normal(score, score*0.12, n), 0, 100)
    return (round(float(np.percentile(s,2.5)),1), round(float(np.percentile(s,97.5)),1), round(float(np.std(s)),2))

def compute_score(event:Dict) -> Dict:
    tone = float(event.get("tone",0) or 0)
    ts = event.get("timestamp", datetime.utcnow().isoformat())
    countries = event.get("countries", [])
    lat, lon = event.get("lat"), event.get("lon")
    sources = event.get("sources", [{"domain": event.get("domain",""), "credibility": 0.5}])

    sev   = event_severity(tone, event.get("mentions",1), event.get("cameo_code",""))
    corr  = corroboration(sources)
    decay = temporal_decay(ts)
    trade = trade_exposure(countries)
    prox  = proximity(lat, lon)
    dd    = ddi_multiplier(event.get("dependency_depth",1))
    res   = resilience_factor()
    market_rx = float(event.get("market_reaction",1.0) or 1.0)
    cyber     = float(event.get("cyber_correlation",0.0) or 0)
    climate   = float(event.get("climate_exacerbation",1.0) or 1.0)
    graph_t   = float(event.get("graph_transmission",0.3) or 0.3)

    weighted = (ALPHA*trade + BETA*min(1,graph_t) + GAMMA*(market_rx-1+0.5)
                + DELTA*cyber + EPSILON*(climate-1+0.5))
    base_score = min(100, sev*corr*decay*weighted*prox*dd/res*10)
    lo, hi, std = bootstrap_ci(base_score)

    level = "CRITICAL" if base_score>=80 else "HIGH" if base_score>=60 else "MEDIUM" if base_score>=35 else "LOW"
    colors = {"CRITICAL":"#ff2222","HIGH":"#ff8800","MEDIUM":"#ffcc00","LOW":"#00aaff"}

    return {
        "score": round(base_score,1), "ci_lower":lo, "ci_upper":hi, "ci_std":std,
        "alert_level": level, "color": colors[level],
        "formatted": f"{round(base_score,1)} [{lo}–{hi}]",
        "breakdown": {
            "severity": round(sev,3), "corroboration": round(corr,3),
            "decay": round(decay,3), "trade_exposure": round(trade,3),
            "proximity": round(prox,3), "depth_multiplier": round(dd,3),
            "resilience_factor": round(res,3)
        }
    }
