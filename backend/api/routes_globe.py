"""API: Globe Data Routes"""
from fastapi import APIRouter
from typing import List, Dict
from backend.database import get_redis
import json

router = APIRouter()

COUNTRY_RISKS = [
    {"iso":"IRN","name":"Iran","risk":78,"sector":"Energy","lat":32.4,"lon":53.7,"color":"#ff4444"},
    {"iso":"RUS","name":"Russia","risk":85,"sector":"Defence","lat":61.5,"lon":105.3,"color":"#ff2222"},
    {"iso":"PAK","name":"Pakistan","risk":62,"sector":"Security","lat":30.4,"lon":69.3,"color":"#ff8800"},
    {"iso":"CHN","name":"China","risk":55,"sector":"Trade","lat":35.9,"lon":104.2,"color":"#ffaa00"},
    {"iso":"YEM","name":"Yemen","risk":80,"sector":"Shipping","lat":15.6,"lon":48.5,"color":"#ff3300"},
    {"iso":"ISR","name":"Israel","risk":72,"sector":"Military","lat":31.0,"lon":34.9,"color":"#ff6600"},
    {"iso":"UKR","name":"Ukraine","risk":88,"sector":"Defence","lat":48.4,"lon":31.2,"color":"#ff1100"},
    {"iso":"SAU","name":"Saudi Arabia","risk":35,"sector":"Energy","lat":23.9,"lon":45.1,"color":"#ffcc00"},
    {"iso":"ARE","name":"UAE","risk":20,"sector":"Trade","lat":23.4,"lon":53.8,"color":"#00cc66"},
    {"iso":"USA","name":"USA","risk":18,"sector":"Diplomacy","lat":37.1,"lon":-95.7,"color":"#00cc66"},
]

SHIPPING_LANES = [
    {"name":"Strait of Hormuz","lat":26.5,"lon":56.8,"tanker_count":32,"india_bound":8,
     "status":"elevated_risk","alert":"⚠️ Iranian naval exercises reported"},
    {"name":"Strait of Malacca","lat":3.5,"lon":101.0,"tanker_count":85,"india_bound":15,
     "status":"normal","alert":None},
    {"name":"Bab-el-Mandeb","lat":12.6,"lon":43.3,"tanker_count":18,"india_bound":6,
     "status":"high_risk","alert":"🔴 Active Houthi missile threat"},
    {"name":"Suez Canal","lat":30.0,"lon":32.6,"tanker_count":45,"india_bound":20,
     "status":"diversion","alert":"⚠️ Traffic rerouting via Cape of Good Hope"},
]

@router.get("/countries")
async def get_country_risks() -> List[Dict]:
    return COUNTRY_RISKS

@router.get("/shipping")
async def get_shipping_status() -> List[Dict]:
    return SHIPPING_LANES

@router.get("/thermal")
async def get_thermal_markers() -> List[Dict]:
    try:
        from backend.layer01_datasources.nasa_firms_client import fetch_thermal_anomalies
        return await fetch_thermal_anomalies("india")
    except:
        return []
