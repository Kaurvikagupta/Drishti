"""Layer 9: Social Pulse (Reddit)"""
from typing import Dict, List
from loguru import logger
from backend.config import settings

async def fetch_social_pulse() -> Dict:
    if not settings.reddit_client_id:
        return {"available":False,"sentiment":0.0,"trending":[],"post_count":0}
    try:
        import praw
        from backend.layer03_nlp.sentiment_scorer import score_sentiment
        reddit = praw.Reddit(client_id=settings.reddit_client_id,
            client_secret=settings.reddit_client_secret,
            user_agent=settings.reddit_user_agent)
        posts = []
        for sub in ["india","geopolitics","IndianDefence"]:
            try:
                for p in reddit.subreddit(sub).hot(limit=8):
                    posts.append({"title":p.title,"score":p.score,"sub":sub})
            except: pass
        sentiments = [score_sentiment(p["title"])["compound"] for p in posts]
        avg = sum(sentiments)/len(sentiments) if sentiments else 0.0
        trending = [p["title"] for p in sorted(posts,key=lambda x:-x["score"])[:5]]
        return {"available":True,"sentiment":round(avg,3),"trending":trending,"post_count":len(posts)}
    except Exception as e:
        logger.warning(f"Reddit: {e}")
        return {"available":False,"sentiment":0.0,"trending":[],"post_count":0}
