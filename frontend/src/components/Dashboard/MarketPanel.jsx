import React, { useState, useEffect } from "react";
import axios from "axios";

export default function MarketPanel({ data }) {
  const [market, setMarket] = useState(null);

  useEffect(() => {
    const fetch = async () => {
      try {
        const r = await axios.get("http://localhost:8000/api/market/");
        setMarket(r.data.market);
      } catch {
        setMarket({
          brent:{value:89.4,change_pct:1.2},
          inr_usd:{value:83.7,change_pct:-0.3},
          nifty50:{value:22150,change_pct:-0.5},
          gold:{value:2180,change_pct:0.4}
        });
      }
    };
    fetch();
    const i = setInterval(fetch, 60000);
    return ()=>clearInterval(i);
  }, []);

  const fmt = (v) => v ? (typeof v==="number" ? v.toFixed(2) : v) : "N/A";
  const change = (c) => c ? (
    <span className={c>0?"text-red-400":"text-green-400"}>
      {c>0?"+":""}{c.toFixed(2)}%
    </span>
  ) : null;

  const items = market ? [
    {label:"Brent Crude",value:`$${fmt(market.brent?.value)}`,chg:market.brent?.change_pct,icon:"🛢️"},
    {label:"INR/USD",value:fmt(market.inr_usd?.value),chg:market.inr_usd?.change_pct,icon:"💱"},
    {label:"NIFTY 50",value:fmt(market.nifty50?.value),chg:market.nifty50?.change_pct,icon:"📈"},
    {label:"Gold",value:`$${fmt(market.gold?.value)}`,chg:market.gold?.change_pct,icon:"🥇"},
  ] : [];

  return (
    <div className="panel p-3">
      <div className="text-orange-500 font-bold text-xs mb-2 tracking-wider">MARKET PULSE</div>
      <div className="space-y-1.5">
        {items.map(item=>(
          <div key={item.label} className="flex justify-between text-xs">
            <span className="text-gray-400">{item.icon} {item.label}</span>
            <div className="text-right">
              <span className="text-gray-200 font-mono">{item.value}</span>
              <span className="ml-2 text-xs">{change(item.chg)}</span>
            </div>
          </div>
        ))}
        {!market && <div className="text-gray-600 text-xs">Loading market data...</div>}
      </div>
    </div>
  );
}
