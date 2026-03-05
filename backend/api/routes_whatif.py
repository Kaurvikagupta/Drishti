"""API: What-If Simulator Routes"""
from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional, Dict
from backend.layer15_game_theory.whatif_engine import simulate_whatif, get_all_scenarios

router = APIRouter()

class WhatIfRequest(BaseModel):
    scenario: str
    custom_shocks: Optional[Dict] = None

@router.get("/scenarios")
async def list_scenarios():
    return get_all_scenarios()

@router.post("/simulate")
async def simulate(req: WhatIfRequest):
    return simulate_whatif(req.scenario, req.custom_shocks)
