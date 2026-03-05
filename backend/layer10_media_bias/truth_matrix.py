"""Layer 10: Media Bias & Truth Matrix"""
from typing import Dict

BIAS = {
    "reuters.com":{"bias":"center","cred":"high"},
    "bbc.com":{"bias":"center-left","cred":"high"},
    "aljazeera.com":{"bias":"center-left","cred":"high"},
    "thehindu.com":{"bias":"center-left","cred":"high"},
    "ndtv.com":{"bias":"center","cred":"high"},
    "rt.com":{"bias":"pro-russia","cred":"low"},
    "xinhua.net":{"bias":"pro-china","cred":"low"},
    "presstv.ir":{"bias":"pro-iran","cred":"very-low"},
    "worldmonitor.app":{"bias":"center","cred":"medium"},
    "pib.gov.in":{"bias":"pro-india-govt","cred":"official"},
}

def get_bias(domain: str) -> Dict:
    d = domain.lower().replace("www.","")
    return BIAS.get(d, {"bias":"unknown","cred":"medium"})

def get_narrative(domain: str) -> str:
    d = domain.lower()
    if any(x in d for x in ["rt.com","sputnik","tass"]): return "eastern"
    if any(x in d for x in ["xinhua","cgtn","china"]): return "china"
    if any(x in d for x in ["presst","irna"]): return "iran"
    if any(x in d for x in ["thehindu","ndtv","pib","mea"]): return "indian"
    return "western"
