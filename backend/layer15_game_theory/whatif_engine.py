"""Layer 15: What-If Scenario Engine"""
from typing import Dict, List

BASELINE = {
    "oil_price_usd": 85.0, "inr_usd": 83.5, "nifty_energy": 28000,
    "india_growth_pct": 7.2, "inflation_pct": 4.5, "trade_deficit_bn": 23.0
}

SCENARIOS = {
    "hormuz_closure": {
        "name":"Strait of Hormuz Closure","probability":0.12,
        "shocks":{"oil_price_usd":+35,"inr_usd":+3.5,"nifty_energy":-4200,
            "india_growth_pct":-1.8,"inflation_pct":+2.5,"trade_deficit_bn":+12},
        "description":"Iran blocks Hormuz — India loses 38% crude supply",
        "india_response":"Activate SPR, route via Chabahar, emergency OPEC talks"
    },
    "china_taiwan_conflict": {
        "name":"China-Taiwan Military Conflict","probability":0.08,
        "shocks":{"oil_price_usd":+20,"inr_usd":+2,"nifty_energy":-2500,
            "india_growth_pct":-0.8,"inflation_pct":+1.2,"trade_deficit_bn":+5},
        "description":"Taiwan conflict disrupts global supply chains and semiconductors",
        "india_response":"Accelerate PLI semiconductors, diversify electronics imports"
    },
    "russia_escalation": {
        "name":"Russia NATO Escalation","probability":0.15,
        "shocks":{"oil_price_usd":+25,"inr_usd":+1.5,"nifty_energy":-1800,
            "india_growth_pct":-0.5,"inflation_pct":+1.8,"trade_deficit_bn":+8},
        "description":"Russia-NATO escalation disrupts energy markets",
        "india_response":"Lock in oil supply deals, hedge currency exposure"
    },
    "red_sea_blocked": {
        "name":"Red Sea Trade Route Blocked","probability":0.35,
        "shocks":{"oil_price_usd":+10,"inr_usd":+0.8,"nifty_energy":-800,
            "india_growth_pct":-0.3,"inflation_pct":+0.8,"trade_deficit_bn":+4},
        "description":"Houthi attacks force rerouting via Cape of Good Hope",
        "india_response":"Activate IMEC corridor, negotiate Chabahar fast-track"
    },
}

def simulate_whatif(scenario_key: str, custom_shocks: Dict = None) -> Dict:
    scenario = SCENARIOS.get(scenario_key, {})
    shocks = custom_shocks or scenario.get("shocks", {})
    
    whatif = {k: round(v + shocks.get(k, 0), 2) for k, v in BASELINE.items()}
    deltas = {k: round(shocks.get(k, 0), 2) for k in BASELINE}
    delta_pct = {}
    for k, v in BASELINE.items():
        if v != 0 and k in shocks:
            delta_pct[k] = round((shocks[k]/v)*100, 1)
    
    return {
        "scenario": scenario.get("name", scenario_key),
        "probability": scenario.get("probability", 0),
        "description": scenario.get("description",""),
        "baseline": BASELINE,
        "whatif": whatif,
        "deltas": deltas,
        "delta_pct": delta_pct,
        "india_response": scenario.get("india_response",""),
        "comparison_table": [
            {"metric":k,"baseline":BASELINE[k],"whatif":whatif[k],
             "delta":deltas[k],"delta_pct":delta_pct.get(k,"N/A")}
            for k in BASELINE
        ]
    }

def get_all_scenarios() -> List[Dict]:
    return [{"key":k,"name":v["name"],"probability":v["probability"],
             "description":v["description"]} for k,v in SCENARIOS.items()]
