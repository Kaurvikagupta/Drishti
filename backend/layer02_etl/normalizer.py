"""Layer 2: ETL Normalizer + Deduplicator"""
import hashlib, json
from datetime import datetime
from typing import List, Dict, Set
from loguru import logger
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

_seen_urls: Set[str] = set()
_recent_titles: List[str] = []
_vec = TfidfVectorizer(max_features=100, stop_words="english")

def normalize(raw: Dict, source: str = "") -> Dict:
    url = raw.get("url","")
    title = raw.get("title","")
    uid = raw.get("id") or f"d_{hashlib.md5((url or title).encode()).hexdigest()[:10]}"
    ts = raw.get("timestamp") or raw.get("date") or datetime.utcnow().isoformat()
    return {
        "id": uid, "source": source or raw.get("source","unknown"),
        "timestamp": str(ts)[:19],
        "title": (title or "")[:500].strip(),
        "text": (raw.get("text","") or raw.get("summary","") or "")[:3000].strip(),
        "url": url, "domain": raw.get("domain",""),
        "language": raw.get("language","en"), "country": raw.get("country",""),
        "lat": raw.get("lat"), "lon": raw.get("lon"),
        "tone": float(raw.get("tone",0) or 0),
        "themes": raw.get("themes",[]), "persons": raw.get("persons",[]),
        "organizations": raw.get("organizations",[]),
        "entities": [], "relations": [],
        "sector": raw.get("sector",""), "cameo_code": raw.get("cameo_code",""),
        "is_official": raw.get("is_official",False),
        "is_worldmonitor": raw.get("is_worldmonitor",False),
        "worldmonitor_category": raw.get("source_category",""),
        "india_relevance_boost": float(raw.get("india_relevance_boost",1.0)),
        "india_relevant": False, "impact_score": None,
        "processed": False, "graph_added": False,
        "processed_at": datetime.utcnow().isoformat(),
    }

def is_dup(item: Dict) -> bool:
    global _seen_urls, _recent_titles
    url = item.get("url","")
    if url:
        h = hashlib.md5(url.encode()).hexdigest()
        if h in _seen_urls: return True
        _seen_urls.add(h)
        if len(_seen_urls) > 5000: _seen_urls = set(list(_seen_urls)[-2000:])
    title = item.get("title","")
    if title and _recent_titles:
        try:
            titles = _recent_titles[-50:] + [title]
            mat = _vec.fit_transform(titles)
            sims = cosine_similarity(mat[-1:], mat[:-1])
            if np.max(sims) > 0.88: return True
        except: pass
    if title:
        _recent_titles.append(title)
        if len(_recent_titles) > 300: _recent_titles = _recent_titles[-300:]
    return False

async def process_batch(items: List[Dict], source: str = "") -> int:
    from backend.database import get_redis
    redis = get_redis()
    count = 0
    for raw in items:
        n = normalize(raw, source)
        if is_dup(n): continue
        if redis:
            try:
                await redis.setex(f"drishti:event:{n[chr(105)+chr(100)]}", 86400, json.dumps(n))
                await redis.lpush("drishti:events:recent", json.dumps({
                    "id":n["id"],"title":n["title"],"source":n["source"],
                    "timestamp":n["timestamp"],"tone":n["tone"]}))
                await redis.ltrim("drishti:events:recent", 0, 999)
            except: pass
        count += 1
    logger.info(f"ETL: {count}/{len(items)} from {source}")
    return count
