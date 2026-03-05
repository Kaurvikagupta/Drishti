import React, { useState } from "react";
import axios from "axios";
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell } from "recharts";

const SCENARIOS = [
  {key:"hormuz_closure",label:"🚢 Hormuz Closure",prob:"12%"},
  {key:"china_taiwan_conflict",label:"⚔️ China-Taiwan Conflict",prob:"8%"},
  {key:"russia_escalation",label:"💥 Russia-NATO Escalation",prob:"15%"},
  {key:"red_sea_blocked",label:"🌊 Red Sea Blocked",prob:"35%"},
];

export default function WhatIfSimulator() {
  const [scenario, setScenario] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const simulate = async (key) => {
    setLoading(true); setScenario(key);
    try {
      const r = await axios.post("http://localhost:8000/api/whatif/simulate",{scenario:key});
      setResult(r.data);
    } catch {
      // Demo fallback
      setResult(getDemoResult(key));
    } finally { setLoading(false); }
  };

  const getDemoResult = (key) => ({
    scenario: SCENARIOS.find(s=>s.key===key)?.label||key,
    baseline:{oil_price_usd:85,inr_usd:83.5,nifty_energy:28000,india_growth_pct:7.2},
    whatif:{oil_price_usd:120,inr_usd:87,nifty_energy:23800,india_growth_pct:5.4},
    deltas:{oil_price_usd:+35,inr_usd:+3.5,nifty_energy:-4200,india_growth_pct:-1.8},
    india_response:"Activate SPR, activate IMEC corridor, emergency OPEC talks",
    comparison_table:[
      {metric:"Oil Price (USD)",baseline:85,whatif:120,delta:+35,delta_pct:"+41.2%"},
      {metric:"INR/USD",baseline:83.5,whatif:87,delta:+3.5,delta_pct:"+4.2%"},
      {metric:"NIFTY Energy",baseline:28000,whatif:23800,delta:-4200,delta_pct:"-15.0%"},
      {metric:"GDP Growth %",baseline:7.2,whatif:5.4,delta:-1.8,delta_pct:"-25.0%"},
    ]
  });

  return (
    <div className="max-w-5xl mx-auto">
      <h2 className="text-orange-500 text-lg font-bold mb-4 glow-orange">⚡ What-If Scenario Simulator</h2>
      
      <div className="grid grid-cols-2 md:grid-cols-4 gap-3 mb-6">
        {SCENARIOS.map(s=>(
          <button key={s.key} onClick={()=>simulate(s.key)}
            className={`panel p-3 text-left hover:border-orange-500/40 transition-all ${
              scenario===s.key?"border-orange-500/60":""}`}>
            <div className="text-sm text-gray-200">{s.label}</div>
            <div className="text-xs text-gray-500 mt-1">Probability: {s.prob}</div>
          </button>
        ))}
      </div>

      {loading && <div className="text-center text-orange-400 py-8">Simulating scenario...</div>}

      {result && !loading && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="panel p-4">
            <h3 className="text-orange-400 font-bold mb-3">{result.scenario}</h3>
            <div className="overflow-x-auto">
              <table className="w-full text-xs">
                <thead>
                  <tr className="text-gray-500 border-b border-gray-700">
                    <th className="text-left py-1">Metric</th>
                    <th className="text-right">Baseline</th>
                    <th className="text-right">What-If</th>
                    <th className="text-right">Delta</th>
                  </tr>
                </thead>
                <tbody>
                  {result.comparison_table?.map(row=>(
                    <tr key={row.metric} className="border-b border-gray-800">
                      <td className="py-1 text-gray-300">{row.metric}</td>
                      <td className="text-right text-gray-400">{row.baseline}</td>
                      <td className="text-right text-yellow-400 font-mono">{row.whatif}</td>
                      <td className={`text-right font-mono font-bold ${row.delta<0?"text-red-400":"text-orange-400"}`}>
                        {row.delta>0?"+":""}{row.delta_pct||row.delta}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
          
          <div className="panel p-4">
            <h3 className="text-green-400 font-bold mb-3">🇮🇳 India Response</h3>
            <p className="text-gray-300 text-sm leading-relaxed">{result.india_response}</p>
            <div className="mt-4 p-2 bg-red-900/20 rounded border border-red-500/20">
              <div className="text-xs text-red-400 font-bold">Impact Summary</div>
              <div className="text-xs text-gray-400 mt-1">
                Probabilistic scenario — not a deterministic prediction
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
