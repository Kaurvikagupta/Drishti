import React, { useState, useEffect } from "react";
import axios from "axios";
import GlobeView from "./components/Globe/GlobeView";
import StrategicSummary from "./components/Dashboard/StrategicSummary";
import AlertCenter from "./components/Dashboard/AlertCenter";
import SectorPanels from "./components/Dashboard/SectorPanels";
import MarketPanel from "./components/Dashboard/MarketPanel";
import FreshnessPanel from "./components/Dashboard/FreshnessPanel";
import WhyThisMatters from "./components/Dashboard/WhyThisMatters";
import WhatIfSimulator from "./components/Analytics/WhatIfSimulator";
import SchemeVulnerability from "./components/Analytics/SchemeVulnerability";
import EarlyWarnings from "./components/Analytics/EarlyWarnings";
import WorldMonitorPanel from "./components/WorldMonitor/WorldMonitorPanel";
import QueryInterface from "./components/Common/QueryInterface";
import LayerControls from "./components/Globe/LayerControls";

const API = "http://localhost:8000/api";

export default function App() {
  const [view, setView] = useState("dashboard");
  const [summary, setSummary] = useState(null);
  const [alerts, setAlerts] = useState([]);
  const [selectedAlert, setSelectedAlert] = useState(null);
  const [loading, setLoading] = useState(true);
  const [globeLayer, setGlobeLayer] = useState("risk");

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 60000);
    return () => clearInterval(interval);
  }, []);

  const fetchData = async () => {
    try {
      const [sumRes, alertRes] = await Promise.all([
        axios.get(`${API}/dashboard/summary`).catch(() => ({data: getDemoSummary()})),
        axios.get(`${API}/alerts/`).catch(() => ({data: getDemoAlerts()}))
      ]);
      setSummary(sumRes.data);
      setAlerts(alertRes.data);
    } catch(e) {
      setSummary(getDemoSummary());
      setAlerts(getDemoAlerts());
    } finally { setLoading(false); }
  };

  const getDemoSummary = () => ({
    global_stability_index: 58, india_vulnerability_index: 41,
    resilience_score: 64, top_driver: "Middle East Energy",
    active_alerts: {CRITICAL:1, HIGH:3, MEDIUM:6, LOW:12},
    brent_crude: 89.4, inr_usd: 83.7, nifty50: 22150
  });

  const getDemoAlerts = () => ([
    {id:"1",title:"Iranian forces conduct exercises near Hormuz Strait",level:"HIGH",
     score:72.3,timestamp:"2026-03-05T08:00:00",countries:["IRN"],sector:"Energy",
     why_matters:"India imports 38% crude via Hormuz. Insurance costs rising.",verified:true},
    {id:"2",title:"Houthi missile attack on Red Sea commercial shipping",level:"HIGH",
     score:68.1,timestamp:"2026-03-05T06:30:00",countries:["YEM"],sector:"Trade",
     why_matters:"30% India-Europe trade through Red Sea. Freight costs up 40%.",verified:true},
    {id:"3",title:"China announces semiconductor export restrictions expansion",level:"MEDIUM",
     score:52.0,timestamp:"2026-03-05T04:00:00",countries:["CHN"],sector:"Technology",
     why_matters:"PLI Electronics Rs.76,000 Cr scheme timeline at risk.",verified:false},
    {id:"4",title:"Russia-India Su-57 defence deal formalized",level:"MEDIUM",
     score:41.2,timestamp:"2026-03-04T18:00:00",countries:["RUS"],sector:"Defence",
     why_matters:"Strengthens India air power but may draw western pressure.",verified:false},
    {id:"5",title:"Pakistan receives IMF emergency stabilization package",level:"LOW",
     score:28.5,timestamp:"2026-03-04T14:00:00",countries:["PAK"],sector:"Security",
     why_matters:"Short-term stability. Reduces immediate border conflict risk.",verified:false},
  ]);

  const navItems = [
    {key:"dashboard",label:"🌐 Dashboard"},
    {key:"whatif",label:"⚡ What-If"},
    {key:"schemes",label:"🏛️ Schemes"},
    {key:"warnings",label:"⚠️ Warnings"},
    {key:"worldmonitor",label:"🔭 WorldMonitor"},
    {key:"query",label:"🧠 Query"},
  ];

  return (
    <div className="h-screen w-screen overflow-hidden bg-space flex flex-col">
      {/* Header */}
      <header className="flex items-center justify-between px-4 py-2 border-b border-green-900/30 bg-space/90 z-50">
        <div className="flex items-center gap-3">
          <span className="text-orange-500 font-black text-xl tracking-widest glow-orange">DRISHTI</span>
          <span className="text-gray-400 text-xs">v5.3 SARVATRA</span>
          <span className="w-2 h-2 rounded-full bg-green-400 pulse"></span>
          <span className="text-green-400 text-xs">LIVE</span>
        </div>
        <nav className="flex gap-1">
          {navItems.map(n => (
            <button key={n.key} onClick={() => setView(n.key)}
              className={`px-3 py-1 rounded text-xs transition-all ${
                view===n.key ? "bg-orange-600 text-white" : "text-gray-400 hover:text-white hover:bg-white/5"
              }`}>{n.label}</button>
          ))}
        </nav>
        <div className="text-xs text-gray-500">
          {summary ? `🛡️ India Vulnerability: ${summary.india_vulnerability_index}` : "Loading..."}
        </div>
      </header>

      {/* Main Content */}
      {view === "dashboard" && (
        <div className="flex flex-1 overflow-hidden">
          {/* Left Panel */}
          <div className="w-72 flex flex-col gap-2 p-2 overflow-y-auto">
            {summary && <StrategicSummary data={summary} />}
            <MarketPanel data={summary} />
            <FreshnessPanel />
          </div>

          {/* Globe */}
          <div className="flex-1 relative">
            <GlobeView alerts={alerts} layer={globeLayer} />
            <div className="absolute top-2 left-2">
              <LayerControls active={globeLayer} onChange={setGlobeLayer} />
            </div>
          </div>

          {/* Right Panel */}
          <div className="w-80 flex flex-col gap-2 p-2 overflow-y-auto">
            <AlertCenter alerts={alerts} onSelect={setSelectedAlert} />
            {selectedAlert && <WhyThisMatters alert={selectedAlert} />}
            <SectorPanels />
          </div>
        </div>
      )}

      {view === "whatif" && <div className="flex-1 overflow-auto p-4"><WhatIfSimulator /></div>}
      {view === "schemes" && <div className="flex-1 overflow-auto p-4"><SchemeVulnerability /></div>}
      {view === "warnings" && <div className="flex-1 overflow-auto p-4"><EarlyWarnings /></div>}
      {view === "worldmonitor" && <div className="flex-1 overflow-auto p-4"><WorldMonitorPanel /></div>}
      {view === "query" && <div className="flex-1 overflow-auto p-4"><QueryInterface /></div>}

      {/* Footer */}
      <footer className="text-center text-gray-600 text-xs py-1 border-t border-green-900/20">
        DRISHTI v5.3 SARVATRA — JAI HIND 🇮🇳 | Zero Cost | 17 Layers | 70+ Sources
      </footer>
    </div>
  );
}
