"""Layer 16: GraphRAG Query Engine"""
import json
from typing import Dict, List
from loguru import logger
from backend.database import get_redis, cache_get

async def query_intelligence(question: str) -> Dict:
    question_lower = question.lower()
    context_parts = []
    
    # 1. Get recent events from Redis
    redis = get_redis()
    if redis:
        try:
            recent_raw = await redis.lrange("drishti:events:recent", 0, 20)
            events = [json.loads(r) for r in recent_raw if r]
            # Simple keyword match
            relevant = [e for e in events if any(
                w in (e.get("title","")+"").lower() for w in question_lower.split()
                if len(w) > 3
            )][:5]
            if relevant:
                context_parts.append("RECENT RELEVANT EVENTS:")
                for e in relevant:
                    context_parts.append(f"- {e.get('title','')} ({e.get('source','')})")
        except: pass
    
    # 2. Get market context
    try:
        from backend.layer08_market.market_data import fetch_market_data
        market = await fetch_market_data()
        brent = market.get("brent",{}).get("value")
        inr = market.get("inr_usd",{}).get("value")
        if brent: context_parts.append(f"CURRENT BRENT CRUDE: ${brent}/barrel")
        if inr: context_parts.append(f"CURRENT INR/USD: {inr}")
    except: pass
    
    # 3. Query LLM with context
    context = "
".join(context_parts)
    full_prompt = f"""Intelligence Query: {question}

Available Context:
{context}

Provide a concise intelligence briefing answering the query with India-focused analysis."""
    
    try:
        from backend.layer14_llm_council.council import council_analyze
        result = await council_analyze(question, context)
        return {"answer": result["consensus"], "sources": context_parts[:5],
                "models": result["models_consulted"], "context_used": bool(context_parts)}
    except Exception as e:
        logger.warning(f"RAG query: {e}")
        return {"answer":"LLM not configured. Add GROQ_API_KEY or GEMINI_API_KEY to .env",
                "sources":[],"models":[],"context_used":False}
