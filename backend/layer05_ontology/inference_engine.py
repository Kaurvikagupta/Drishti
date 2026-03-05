"""Layer 5: OWL Ontology Inference Engine"""
from typing import List, Dict

RULES = [
    ("country","IRN","India.Energy.threat","Iran involvement threatens India energy via Hormuz"),
    ("country","SAU","India.Energy.affected","Saudi Arabia affects India oil supply"),
    ("country","PAK","India.Security.elevated","Pakistan involvement elevates security risk"),
    ("country","CHN","India.Tech.affected","China affects India supply chains"),
    ("country","RUS","India.Defence.affected","Russia affects India defence supply"),
    ("country","UKR","India.Agriculture.affected","Ukraine conflict affects fertilizer supply"),
    ("country","ARE","India.Trade.affected","UAE affects India remittances"),
    ("tone","negative","India.Stability.alert","Highly negative events signal instability"),
]

def apply_rules(event: Dict) -> List[Dict]:
    inferred = []
    countries = [c.upper()[:3] if isinstance(c,str) else c.get("text","").upper()[:3]
                 for c in event.get("countries", event.get("entities",[]))]
    tone = float(event.get("tone",0) or 0)
    for rule in RULES:
        rtype, trigger, consequence, explanation = rule
        triggered = False
        if rtype == "country" and trigger in countries: triggered = True
        elif rtype == "tone" and trigger == "negative" and tone < -5: triggered = True
        if triggered:
            inferred.append({"consequence": consequence, "explanation": explanation,
                "confidence": 0.75, "rule": f"{rtype}:{trigger}"})
    return inferred

def get_sector_risks(inferences: List[Dict]) -> Dict:
    risks = {"Energy":0,"Security":0,"Economy":0,"Agriculture":0,"Tech":0,"Defence":0,"Trade":0}
    for inf in inferences:
        c = inf["consequence"]
        for k in risks:
            if k in c: risks[k] = min(100, risks[k]+20)
    return risks
