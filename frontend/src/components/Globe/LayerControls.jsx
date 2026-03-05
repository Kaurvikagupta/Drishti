import React from "react";

const LAYERS = [
  {key:"risk",label:"Risk","icon":"🔴"},
  {key:"trade",label:"Trade","icon":"📦"},
  {key:"energy",label:"Energy","icon":"⚡"},
  {key:"military",label:"Military","icon":"🛡️"},
  {key:"cyber",label:"Cyber","icon":"💻"},
  {key:"climate",label:"Climate","icon":"🌦️"},
];

export default function LayerControls({ active, onChange }) {
  return (
    <div className="panel p-2 flex flex-col gap-1">
      <div className="text-xs text-green-400 mb-1">Globe Layers</div>
      {LAYERS.map(l => (
        <button key={l.key} onClick={() => onChange(l.key)}
          className={`text-xs px-2 py-1 rounded text-left transition-all ${
            active===l.key ? "bg-orange-600/30 text-orange-400 border border-orange-500/30"
                          : "text-gray-400 hover:bg-white/5"
          }`}>
          {l.icon} {l.label}
        </button>
      ))}
    </div>
  );
}
