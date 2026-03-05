"""Layer 7: Physical World Verification"""
from typing import Dict
from loguru import logger

async def verify_event(event: Dict) -> Dict:
    lat, lon = event.get("lat"), event.get("lon")
    result = {"firms_verified":False,"confidence":"low","confidence_pct":50,
              "info_op_flag":False,"explanation":"Verification pending"}
    if lat and lon:
        try:
            from backend.layer01_datasources.nasa_firms_client import verify_location
            firms = await verify_location(float(lat), float(lon))
            if firms.get("verified"):
                result.update({"firms_verified":True,"confidence":"high","confidence_pct":90,
                    "explanation":"✅ NASA FIRMS thermal anomaly confirms physical activity"})
            else:
                result["explanation"] = "⚠️ No satellite confirmation"
        except Exception as e:
            logger.warning(f"Verification: {e}")
    credibility = event.get("credibility_score", 0.5)
    if credibility < 0.4 and not result["firms_verified"]:
        result["info_op_flag"] = True
        result["explanation"] += " ⚠️ POTENTIAL INFO-OP: Low credibility, no satellite verification"
    return result
