"""Layer 4: Neo4j Knowledge Graph"""
from typing import List, Dict
from loguru import logger
from backend.database import neo4j_run

async def add_event_node(event: Dict) -> bool:
    q = """MERGE (e:Event {id:$id})
    SET e.title=$title, e.timestamp=$timestamp, e.tone=$tone,
        e.source=$source, e.url=$url, e.sector=$sector
    RETURN e.id"""
    try:
        await neo4j_run(q, {"id":event.get("id",""), "title":event.get("title",""),
            "timestamp":event.get("timestamp",""), "tone":event.get("tone",0),
            "source":event.get("source",""), "url":event.get("url",""), "sector":event.get("sector","")})
        return True
    except Exception as e:
        logger.warning(f"Neo4j add event: {e}"); return False

async def add_country_node(name: str) -> bool:
    try:
        await neo4j_run("MERGE (c:Country {name:$name}) RETURN c", {"name":name}); return True
    except: return False

async def link_event_country(event_id: str, country: str) -> bool:
    q = """MATCH (e:Event {id:$eid}) MERGE (c:Country {name:$c}) MERGE (e)-[:INVOLVES]->(c) RETURN e.id"""
    try:
        await neo4j_run(q, {"eid":event_id,"c":country}); return True
    except: return False

async def get_graph_stats() -> Dict:
    try:
        nodes = await neo4j_run("MATCH (n) RETURN count(n) as count")
        rels = await neo4j_run("MATCH ()-[r]->() RETURN count(r) as count")
        return {"nodes": nodes[0]["count"] if nodes else 0,
                "relationships": rels[0]["count"] if rels else 0}
    except: return {"nodes":0,"relationships":0}
