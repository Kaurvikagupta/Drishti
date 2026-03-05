import React from "react";

export default function StrategicSummary({ data }) {
  if (!data) return null;
  const vul = data.india_vulnerability_index || 41;
  const stab = data.global_stability_index || 58;
  
  return (
    <div className="panel p-3">
      <div className="text-orange-500 font-bold text-xs mb-2 tracking-wider">STRATEGIC SUMMARY</div>
      <div className="space-y-2 text-xs">
        <div className="flex justify-between">
          <span className="text-gray-400">Global Stability</span>
          <span className="text-yellow-400 font-mono">{stab}</span>
        </div>
        <div className="w-full bg-gray-800 rounded-full h-1">
          <div className="bg-yellow-500 h-1 rounded-full" style={{width:`${stab}%`}}/>
        </div>
        
        <div className="flex justify-between mt-2">
          <span className="text-gray-400">India Vulnerability</span>
          <span className={`font-mono ${vul>60?"text-red-400":vul>40?"text-orange-400":"text-green-400"}`}>{vul}</span>
        </div>
        <div className="w-full bg-gray-800 rounded-full h-1">
          <div className={`h-1 rounded-full ${vul>60?"bg-red-500":vul>40?"bg-orange-500":"bg-green-500"}`}
               style={{width:`${vul}%`}}/>
        </div>
        
        <div className="flex justify-between mt-2">
          <span className="text-gray-400">Resilience Score</span>
          <span className="text-green-400 font-mono">{data.resilience_score||64}</span>
        </div>
        <div className="w-full bg-gray-800 rounded-full h-1">
          <div className="bg-green-500 h-1 rounded-full" style={{width:`${data.resilience_score||64}%`}}/>
        </div>
        
        <div className="border-t border-gray-700 pt-2 mt-2">
          <span className="text-gray-500">Top Driver: </span>
          <span className="text-orange-400">{data.top_driver||"Middle East Energy"}</span>
        </div>
        
        <div className="grid grid-cols-4 gap-1 mt-2 text-center">
          {Object.entries(data.active_alerts||{CRITICAL:1,HIGH:3,MEDIUM:6,LOW:12}).map(([lvl,cnt])=>(
            <div key={lvl} className={`rounded p-1 alert-${lvl}`}>
              <div className="font-bold text-sm">{cnt}</div>
              <div className="text-gray-500 text-xs">{lvl[0]}</div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
