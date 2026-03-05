import React, { useState } from "react";

const LEVEL_ICONS = {CRITICAL:"🔴",HIGH:"🟠",MEDIUM:"🟡",LOW:"🔵"};
const SECTOR_ICONS = {Energy:"⚡",Trade:"📦",Technology:"💻",Defence:"🛡️",Security:"🔒",Economy:"💰"};

export default function AlertCenter({ alerts = [], onSelect }) {
  const [filter, setFilter] = useState("ALL");
  const levels = ["ALL","CRITICAL","HIGH","MEDIUM","LOW"];
  
  const filtered = filter==="ALL" ? alerts : alerts.filter(a=>a.level===filter);
  
  return (
    <div className="panel p-3 flex flex-col" style={{maxHeight:"50vh"}}>
      <div className="text-orange-500 font-bold text-xs mb-2 tracking-wider">ALERT CENTER</div>
      <div className="flex gap-1 mb-2 flex-wrap">
        {levels.map(l=>(
          <button key={l} onClick={()=>setFilter(l)}
            className={`text-xs px-2 py-0.5 rounded transition-all ${
              filter===l?"bg-orange-600 text-white":"text-gray-400 hover:bg-white/5"
            }`}>{l}</button>
        ))}
      </div>
      <div className="overflow-y-auto flex-1 space-y-2">
        {filtered.map(a=>(
          <div key={a.id} onClick={()=>onSelect(a)}
            className={`alert-${a.level} p-2 rounded cursor-pointer hover:brightness-125 transition-all`}>
            <div className="flex items-start justify-between gap-2">
              <span className="text-xs">{LEVEL_ICONS[a.level]||"⚪"}</span>
              <div className="flex-1">
                <div className="text-xs text-gray-200 line-clamp-2">{a.title}</div>
                <div className="flex gap-2 mt-1 text-xs text-gray-500">
                  <span>{SECTOR_ICONS[a.sector]||"📌"} {a.sector}</span>
                  <span className="ml-auto font-mono text-orange-400">{a.score?.toFixed?.(1)||a.score}</span>
                </div>
              </div>
            </div>
          </div>
        ))}
        {filtered.length===0&&<div className="text-gray-600 text-xs text-center py-4">No alerts</div>}
      </div>
    </div>
  );
}
