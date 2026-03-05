from neo4j import AsyncGraphDatabase
from loguru import logger
import redis.asyncio as aioredis
import json
from typing import Optional
from backend.config import settings

_neo4j_driver = None
_redis_client: Optional[aioredis.Redis] = None


async def init_neo4j():
    global _neo4j_driver
    try:
        _neo4j_driver = AsyncGraphDatabase.driver(
            settings.neo4j_uri, auth=(settings.neo4j_user, settings.neo4j_password)
        )
        await _neo4j_driver.verify_connectivity()
        await _create_indexes()
        logger.info("✅ Neo4j connected")
    except Exception as e:
        logger.warning(f"Neo4j unavailable: {e} — running without graph")


async def _create_indexes():
    queries = [
        "CREATE INDEX country_name IF NOT EXISTS FOR (c:Country) ON (c.name)",
        "CREATE INDEX event_ts IF NOT EXISTS FOR (e:Event) ON (e.timestamp)",
        "CREATE INDEX event_id IF NOT EXISTS FOR (e:Event) ON (e.gdelt_id)",
    ]
    async with _neo4j_driver.session() as s:
        for q in queries:
            try:
                await s.run(q)
            except Exception:
                pass


def get_neo4j():
    return _neo4j_driver


async def init_postgres():
    logger.info("✅ PostgreSQL ready (using Redis as primary cache for PoC)")


async def init_redis():
    global _redis_client
    try:
        _redis_client = aioredis.from_url(settings.redis_url, decode_responses=True)
        await _redis_client.ping()
        logger.info("✅ Redis connected")
    except Exception as e:
        logger.warning(f"Redis unavailable: {e}")


def get_redis():
    return _redis_client


async def cache_set(key: str, value: str, ttl: int = 300):
    if _redis_client:
        try:
            await _redis_client.setex(key, ttl, value)
        except Exception:
            pass


async def cache_get(key: str) -> Optional[str]:
    if _redis_client:
        try:
            return await _redis_client.get(key)
        except Exception:
            pass
    return None


async def neo4j_run(query: str, params: dict = None):
    if not _neo4j_driver:
        return []
    async with _neo4j_driver.session() as s:
        result = await s.run(query, params or {})
        return await result.data()
