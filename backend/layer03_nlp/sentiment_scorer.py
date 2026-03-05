"""Layer 3: Sentiment Scoring"""
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from typing import Dict

_a = SentimentIntensityAnalyzer()

def score_sentiment(text: str) -> Dict:
    if not text: return {"compound": 0.0, "pos": 0.0, "neg": 0.0, "neu": 1.0}
    return _a.polarity_scores(text[:512])

def get_tone(text: str) -> float:
    return score_sentiment(text).get("compound", 0.0)
