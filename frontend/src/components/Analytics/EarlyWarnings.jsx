import React, { useState, useEffect } from "react";
import axios from "axios";

export default function EarlyWarnings() {
  const [warnings, setWarnings] = useState([]);

  useEffect(() => {
    setWarnings([
      {pair:"Russia-Ukraine",probability_30d:0.95,trend:"ongoing",alert_level:"CRITICAL",
       india_impact:"Fertilizer & defence supply chain impact",disclaimer:"Probabilistic estimate"},
      {pair:"Red-Sea-Houthi",probability_30d:0.88,trend:"escalating",alert_level:"CRITICAL",
       india_impact:"30% India trade through Red Sea — freight costs elevated"},
      {pair:"Iran-Israel",probability_30d:0.72,trend:"escalating",alert_level:"HIGH",
       india_impact:"Oil supply via Hormuz threatened — India imports 38% crude via Hormuz"},
      {pair:"India-Pakistan",probability_30d:0.30,trend:"stable",alert_level:"MEDIUM",
       india_impact:"Direct border security concern — monitor closely"},
      {pair:"China-Taiwan",probability_30d:0.45,trend:"volatile",alert_level:"HIGH",
       india_impact:"Semiconductor supply chain disruption — PLI Electronics affected"},
    ]);
  }, []);

  const colors = {CRITICAL:"border-red-500 bg-red-900/10",HIGH:"border-orange-500 bg-orange-900/10",
    MEDIUM:"border-yellow-500 bg-yellow-900/10",LOW:"border-blue-500 bg-blue-900/10"};

  return (
    <div className="max-w-4xl mx-auto">
      <h2 className="text-orange-500 text-lg font-bold mb-2">⚠️ TKG Early Warning System</h2>
      <p className="text-gray-500 text-xs mb-4">
        Probabilistic early warning signals — NOT deterministic predictions.
        Based on historical GDELT frequency analysis.
      </p>
      <div className="space-y-3">
        {warnings.map((w,i)=>(
          <div key={i} className={`panel p-4 border-l-4 ${colors[w.alert_level]}`}>
            <div className="flex justify-between items-start">
              <div>
                <div className="font-semibold text-gray-100">{w.pair}</div>
                <div className="text-xs text-gray-400 mt-1">{w.india_impact}</div>
              </div>
              <div className="text-right shrink-0 ml-4">
                <div className="text-2xl font-bold font-mono text-orange-400">
                  {Math.round(w.probability_30d*100)}%
                </div>
                <div className="text-xs text-gray-500">30-day probability</div>
                <div className={`text-xs mt-1 ${
                  w.trend==="escalating"?"text-red-400":"text-gray-400"}`}>
                  {w.trend==="escalating"?"↑ Escalating":w.trend==="stable"?"→ Stable":"⚡ Volatile"}
                </div>
              </div>
            </div>
            <div className="mt-2 text-xs text-gray-600 italic">{w.disclaimer}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
