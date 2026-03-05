"""Layer 3: NLP Entity Extraction"""
from typing import List, Dict
from loguru import logger

_nlp = None

def get_nlp():
    global _nlp
    if _nlp is None:
        try:
            import spacy
            _nlp = spacy.load("en_core_web_sm")
        except Exception as e:
            logger.warning(f"spaCy unavailable: {e}")
    return _nlp

def extract_entities(text: str) -> List[Dict]:
    nlp = get_nlp()
    if not nlp or not text: return []
    doc = nlp(text[:1000])
    return [{"text": ent.text, "label": ent.label_} for ent in doc.ents]

def extract_countries(text: str) -> List[str]:
    return list(set(e["text"] for e in extract_entities(text) if e["label"] in ("GPE","LOC","NORP")))

def is_india_relevant(text: str) -> bool:
    kw = ["india","indian","delhi","mumbai","modi","rupee","inr","nse","bse",
          "new delhi","chennai","kolkata","bangalore","hyderabad","south asia"]
    return any(k in text.lower() for k in kw)
