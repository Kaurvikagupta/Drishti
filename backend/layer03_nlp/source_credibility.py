"""Layer 3: Source Credibility"""
CREDIBILITY = {
    "reuters.com":1.0,"apnews.com":1.0,"bbc.com":0.95,"bbc.co.uk":0.95,
    "thehindu.com":0.90,"ndtv.com":0.85,"livemint.com":0.85,"pib.gov.in":1.0,
    "mea.gov.in":1.0,"aljazeera.com":0.75,"ft.com":0.90,"bloomberg.com":0.90,
    "rt.com":0.35,"presstv.ir":0.25,"xinhua.net":0.40,"worldmonitor.app":0.80,
}

def get_credibility(domain: str) -> float:
    return CREDIBILITY.get(domain.lower().replace("www.",""), 0.50)
