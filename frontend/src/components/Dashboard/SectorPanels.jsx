import React, { useState, useEffect } from "react";
import axios from "axios";

const ICONS = {Energy:"⚡",Defence:"🛡️",Technology:"💻",Trade:"📦",Currency:"💱",Agriculture:"🌾"};

export default function SectorPanels() {
  const [sectors, setSectors] = useState({
    Energy:{score:62,driver:"Brent $89",trend:"rising"},
    Defence:{score:45,driver:"Russia ongoing",trend:"stable"},
    Technology:{score:38,driver:"Chip supply",trend:"stable"},
    Trade:{score:55,driver:"Red Sea",trend:"improving"},
    Currency:{score:42,driver:"USD strength",trend:"stable"},
    Agriculture:{score:35,driver:"Fertilizers",trend:"declining"},
  });

  const color = s => s>=70?"text-red-400":s>=50?"text-orange-400":s>=30?"text-yellow-400":"text-green-400";
  const bg = s => s>=70?"bg-red-500":s>=50?"bg-orange-500":s>=30?"bg-yellow-500":"bg-green-500";

  return (
    <div className="panel p-3">
      <div className="text-orange-500 font-bold text-xs mb-2 tracking-wider">SECTOR RISK SCORES</div>
      <div className="space-y-2">
        {Object.entries(sectors).map(([name,data])=>(
          <div key={name} className="flex items-center gap-2">
            <span className="text-sm w-4">{ICONS[name]}</span>
            <div className="flex-1">
              <div className="flex justify-between text-xs mb-0.5">
                <span className="text-gray-300">{name}</span>
                <span className={`font-mono ${color(data.score)}`}>{data.score}</span>
              </div>
              <div className="w-full bg-gray-800 rounded-full h-1">
                <div className={`${bg(data.score)} h-1 rounded-full transition-all`}
                     style={{width:`${data.score}%`}}/>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
