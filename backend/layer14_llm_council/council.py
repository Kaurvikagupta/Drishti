"""Layer 14: Multi-LLM Consensus Council"""
import asyncio, json
from typing import List, Dict, Optional
from loguru import logger
from backend.config import settings

async def query_groq(prompt: str, system: str = "") -> Optional[str]:
    if not settings.groq_api_key: return None
    try:
        from groq import Groq
        client = Groq(api_key=settings.groq_api_key)
        msgs = []
        if system: msgs.append({"role":"system","content":system})
        msgs.append({"role":"user","content":prompt})
        resp = client.chat.completions.create(model="llama-3.3-70b-versatile",
            messages=msgs, max_tokens=500, temperature=0.3)
        return resp.choices[0].message.content
    except Exception as e:
        logger.warning(f"Groq: {e}"); return None

async def query_gemini(prompt: str, system: str = "") -> Optional[str]:
    if not settings.gemini_api_key: return None
    try:
        import google.generativeai as genai
        genai.configure(api_key=settings.gemini_api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        full = f"{system}

{prompt}" if system else prompt
        resp = model.generate_content(full)
        return resp.text
    except Exception as e:
        logger.warning(f"Gemini: {e}"); return None

async def query_ollama(prompt: str, model: str = "mistral") -> Optional[str]:
    try:
        import aiohttp
        payload = {"model":model,"prompt":prompt,"stream":False}
        async with aiohttp.ClientSession() as s:
            async with s.post(f"{settings.ollama_base_url}/api/generate",
                json=payload, timeout=aiohttp.ClientTimeout(total=30)) as r:
                if r.status == 200:
                    d = await r.json()
                    return d.get("response","")
    except Exception as e:
        logger.warning(f"Ollama: {e}"); return None

DRISHTI_SYSTEM = """You are DRISHTI, India's premier geopolitical intelligence analyst.
Analyze events for their impact on India's national interests.
Be concise, factual, and cite data. Focus on: energy security, defence, trade, economy.
Always end with: WHY THIS MATTERS TO INDIA: [1-2 sentences]"""

async def council_analyze(event_title: str, event_context: str = "") -> Dict:
    prompt = f"""Analyze this geopolitical event for India impact:
EVENT: {event_title}
CONTEXT: {event_context}
Provide: 1) Threat level (CRITICAL/HIGH/MEDIUM/LOW) 2) Key risks to India 3) Recommended action"""

    results = await asyncio.gather(
        query_groq(prompt, DRISHTI_SYSTEM),
        query_gemini(prompt, DRISHTI_SYSTEM),
        return_exceptions=True
    )
    
    responses = []
    if isinstance(results[0], str) and results[0]: responses.append({"model":"groq_llama3.3","response":results[0]})
    if isinstance(results[1], str) and results[1]: responses.append({"model":"gemini_flash","response":results[1]})
    
    # Try Ollama as fallback
    if not responses:
        ollama_resp = await query_ollama(f"{DRISHTI_SYSTEM}

{prompt}")
        if ollama_resp: responses.append({"model":"ollama_mistral","response":ollama_resp})
    
    consensus = responses[0]["response"] if responses else "Intelligence analysis unavailable — check API keys"
    return {"responses":responses,"consensus":consensus,
        "models_consulted":[r["model"] for r in responses],
        "consensus_method":"majority_first_available"}

async def get_why_matters_india(event: Dict) -> str:
    title = event.get("title","")
    context = f"Tone: {event.get('tone',0)}, Countries: {event.get('countries',[])}"
    result = await council_analyze(title, context)
    resp = result.get("consensus","")
    if "WHY THIS MATTERS" in resp:
        return resp.split("WHY THIS MATTERS TO INDIA:")[-1].strip()[:300]
    return resp[:300] if resp else "Analysis pending — LLM council not configured"
