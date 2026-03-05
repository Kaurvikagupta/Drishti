"""Layer 1: APScheduler — All data collection jobs"""
import asyncio
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger
from apscheduler.triggers.cron import CronTrigger
from loguru import logger

async def _run_job(name:str, coro):
    try: await coro; logger.info(f"✅ {name} done")
    except Exception as e: logger.error(f"❌ {name}: {e}")

async def job_gdelt():
    from backend.layer01_datasources.gdelt_client import fetch_india_events, fetch_hotspot_events
    from backend.layer02_etl.normalizer import process_batch
    from backend.layer02_etl.freshness_tracker import update_freshness
    items=await fetch_india_events()
    items+=await fetch_hotspot_events()
    n=await process_batch(items,"gdelt")
    await update_freshness("gdelt",n)

async def job_pib():
    from backend.layer01_datasources.pib_rss_client import fetch_india_govt_news, fetch_global_news
    from backend.layer02_etl.normalizer import process_batch
    from backend.layer02_etl.freshness_tracker import update_freshness
    items=await fetch_india_govt_news()
    items+=await fetch_global_news()
    n=await process_batch(items,"rss")
    await update_freshness("pib_rss",n)

async def job_energy():
    from backend.layer01_datasources.eia_client import fetch_energy_prices
    from backend.layer02_etl.freshness_tracker import update_freshness
    p=await fetch_energy_prices()
    await update_freshness("eia_energy",1 if p else 0)

async def job_worldmonitor():
    from backend.layer01_datasources.worldmonitor_client import fetch_all_worldmonitor
    from backend.layer02_etl.normalizer import process_batch
    items=await fetch_all_worldmonitor()
    await process_batch(items,"worldmonitor")

async def job_firms():
    from backend.layer01_datasources.nasa_firms_client import fetch_thermal_anomalies
    from backend.layer02_etl.freshness_tracker import update_freshness
    a=await fetch_thermal_anomalies()
    await update_freshness("nasa_firms",len(a))

async def start_scheduler() -> AsyncIOScheduler:
    sch=AsyncIOScheduler(timezone="Asia/Kolkata")
    sch.add_job(job_gdelt,IntervalTrigger(minutes=15),id="gdelt",replace_existing=True)
    sch.add_job(job_pib,IntervalTrigger(minutes=15),id="pib",replace_existing=True)
    sch.add_job(job_energy,IntervalTrigger(minutes=15),id="energy",replace_existing=True)
    sch.add_job(job_worldmonitor,IntervalTrigger(minutes=15),id="wm",replace_existing=True)
    sch.add_job(job_firms,IntervalTrigger(hours=3),id="firms",replace_existing=True)
    sch.start()
    await asyncio.gather(job_gdelt(),job_pib(),job_energy(),return_exceptions=True)
    logger.info(f"✅ Scheduler: {len(sch.get_jobs())} jobs running")
    return sch

async def stop_scheduler(sch):
    if sch and sch.running: sch.shutdown(wait=False)
