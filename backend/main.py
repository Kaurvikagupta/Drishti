"""
DRISHTI v5.3 SARVATRA — FastAPI Main
Global Geopolitical Intelligence Platform
Jai Shree Mahakal! 🇮🇳
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger

from backend.config import settings
from backend.database import init_neo4j, init_postgres, init_redis

from backend.api.routes_dashboard import router as dashboard_router
from backend.api.routes_alerts import router as alerts_router
from backend.api.routes_query import router as query_router
from backend.api.routes_globe import router as globe_router
from backend.api.routes_market import router as market_router
from backend.api.routes_whatif import router as whatif_router
from backend.api.routes_schemes import router as schemes_router
from backend.api.websocket_manager import router as ws_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 DRISHTI v5.3 SARVATRA starting...")
    await init_postgres()
    await init_neo4j()
    await init_redis()

    # Start scheduler
    try:
        from backend.layer01_datasources.scheduler import start_scheduler
        app.state.scheduler = await start_scheduler()
        logger.info("📡 Scheduler running")
    except Exception as e:
        logger.warning(f"Scheduler start failed: {e}")

    logger.info("✅ DRISHTI ready — Jai Hind! 🇮🇳")
    yield
    logger.info("🛑 DRISHTI shutting down...")


app = FastAPI(
    title="DRISHTI v5.3 SARVATRA",
    description="Global Geopolitical Intelligence Platform",
    version="5.3.0",
    docs_url="/api/docs",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(dashboard_router, prefix="/api/dashboard", tags=["Dashboard"])
app.include_router(alerts_router,   prefix="/api/alerts",    tags=["Alerts"])
app.include_router(query_router,    prefix="/api/query",     tags=["Query"])
app.include_router(globe_router,    prefix="/api/globe",     tags=["Globe"])
app.include_router(market_router,   prefix="/api/market",    tags=["Market"])
app.include_router(whatif_router,   prefix="/api/whatif",    tags=["WhatIf"])
app.include_router(schemes_router,  prefix="/api/schemes",   tags=["Schemes"])
app.include_router(ws_router,                                tags=["WebSocket"])


@app.get("/")
async def root():
    return {"system": "DRISHTI v5.3 SARVATRA", "status": "operational",
            "layers": 17, "cost": "Rs.0", "message": "Jai Hind 🇮🇳"}

@app.get("/api/health")
async def health():
    return {"status": "healthy", "version": "5.3.0"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host=settings.api_host,
                port=settings.api_port, reload=True)
