"""API: WebSocket Manager for live updates"""
import asyncio, json
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import List
from loguru import logger

router = APIRouter()
_connections: List[WebSocket] = []

@router.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    _connections.append(ws)
    logger.info(f"WS connected. Total: {len(_connections)}")
    try:
        while True:
            # Send periodic updates
            await asyncio.sleep(30)
            try:
                from backend.api.routes_dashboard import get_summary
                summary = await get_summary()
                await ws.send_text(json.dumps({"type":"summary","data":summary}))
            except: break
    except WebSocketDisconnect:
        _connections.remove(ws)
        logger.info("WS disconnected")

async def broadcast(msg: dict):
    dead = []
    for ws in _connections:
        try: await ws.send_text(json.dumps(msg))
        except: dead.append(ws)
    for ws in dead: _connections.remove(ws)
