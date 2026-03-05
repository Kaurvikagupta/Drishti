import React, { useState, useEffect } from "react";
import axios from "axios";

export default function FreshnessPanel() {
  const [panel, setPanel] = useState({
    gdelt:{label:"GDELT Events",icon:"📰",delay:"15min",status:"live",color:"#00ff88"},
    pib_rss:{label:"India Govt",icon:"🏛️",delay:"8min",status:"live",color:"#00ff88"},
    worldmonitor:{label:"WorldMonitor",icon:"🌐",delay:"12min",status:"live",color:"#00ff88"},
    nasa_firms:{label:"NASA Thermal",icon:"🛰️",delay:"2h",status:"live",color:"#00ff88"},
    markets:{label:"Markets",icon:"📈",delay:"Live",status:"live",color:"#00ff88"},
  });

  useEffect(() => {
    const fetch = async () => {
      try {
        const r = await axios.get("http://localhost:8000/api/dashboard/freshness");
        setPanel(r.data);
      } catch {}
    };
    fetch();
  }, []);

  return (
    <div className="panel p-3">
      <div className="text-orange-500 font-bold text-xs mb-2 tracking-wider">DATA FRESHNESS</div>
      <div className="space-y-1">
        {Object.values(panel).map(s=>(
          <div key={s.label} className="flex justify-between text-xs">
            <span className="text-gray-400">{s.icon} {s.label}</span>
            <span className="font-mono" style={{color:s.color||"#666"}}>{s.delay}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
