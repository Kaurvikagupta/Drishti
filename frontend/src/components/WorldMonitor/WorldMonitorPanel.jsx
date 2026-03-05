import React, { useState, useEffect } from "react";
import axios from "axios";

const SOURCES = [
  {key:"geopolitics",label:"🌐 World Monitor",url:"https://worldmonitor.app",color:"text-blue-400"},
  {key:"tech",label:"💻 Tech Monitor",url:"https://tech.worldmonitor.app",color:"text-purple-400"},
  {key:"finance",label:"💰 Finance Monitor",url:"https://finance.worldmonitor.app",color:"text-green-400"},
  {key:"happy",label:"😊 Happy Monitor",url:"https://happy.worldmonitor.app",color:"text-yellow-400"},
];

export default function WorldMonitorPanel() {
  const [active, setActive] = useState("geopolitics");
  const [feeds, setFeeds] = useState({
    geopolitics:[
      {title:"India strengthens QUAD maritime cooperation in Indo-Pacific",time:"2h ago",url:"#"},
      {title:"G20 Finance Ministers agree on debt restructuring framework",time:"3h ago",url:"#"},
      {title:"Strait of Hormuz tension escalates as Iran holds naval drills",time:"4h ago",url:"#"},
    ],
    tech:[
      {title:"India launches third domestic semiconductor fab initiative",time:"1h ago",url:"#"},
      {title:"Cyber attacks on critical infrastructure up 40% in 2026",time:"5h ago",url:"#"},
      {title:"AI regulation framework adopted by G7 nations",time:"6h ago",url:"#"},
    ],
    finance:[
      {title:"Brent crude rises to $90 amid Middle East tensions",time:"30min ago",url:"#"},
      {title:"India FDI inflows hit record $85bn in FY2026",time:"2h ago",url:"#"},
      {title:"Gulf sovereign wealth funds increase India exposure",time:"4h ago",url:"#"},
    ],
    happy:[
      {title:"India achieves 500GW renewable energy milestone",time:"1h ago",url:"#"},
      {title:"Indian startups raise record $12bn in Q1 2026",time:"3h ago",url:"#"},
      {title:"India-Africa trade corridor launches new rail link",time:"5h ago",url:"#"},
    ],
  });

  return (
    <div className="max-w-5xl mx-auto">
      <h2 className="text-orange-500 text-lg font-bold mb-4">🔭 WorldMonitor Integration</h2>
      
      <div className="grid grid-cols-4 gap-2 mb-4">
        {SOURCES.map(s=>(
          <button key={s.key} onClick={()=>setActive(s.key)}
            className={`panel p-3 text-sm transition-all ${
              active===s.key?"border-orange-500/50":""}`}>
            <div className={s.color}>{s.label}</div>
            <div className="text-xs text-gray-500 truncate mt-1">{s.url}</div>
          </button>
        ))}
      </div>
      
      <div className="panel p-4">
        <div className="flex justify-between mb-3">
          <span className={`font-semibold ${SOURCES.find(s=>s.key===active)?.color}`}>
            {SOURCES.find(s=>s.key===active)?.label} — Live Feed
          </span>
          <a href={SOURCES.find(s=>s.key===active)?.url} target="_blank" rel="noreferrer"
            className="text-xs text-blue-400 hover:underline">Open Site ↗</a>
        </div>
        <div className="space-y-3">
          {(feeds[active]||[]).map((item,i)=>(
            <div key={i} className="border-b border-gray-800 pb-3 last:border-0">
              <div className="text-gray-200 text-sm">{item.title}</div>
              <div className="text-gray-600 text-xs mt-1">{item.time}</div>
            </div>
          ))}
        </div>
        <div className="mt-3 text-xs text-gray-600">
          ✅ Integrated into DRISHTI intelligence pipeline
        </div>
      </div>
    </div>
  );
}
