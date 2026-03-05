import React from "react";

export default function WhyThisMatters({ alert }) {
  if (!alert) return null;
  return (
    <div className="panel p-3 border border-orange-500/20">
      <div className="text-orange-500 font-bold text-xs mb-2">⚠️ WHY THIS MATTERS TO INDIA</div>
      <p className="text-gray-300 text-xs leading-relaxed">{alert.why_matters||"Analysis pending..."}</p>
      {alert.verified && (
        <div className="mt-2 text-xs text-green-400">✅ Satellite Verified</div>
      )}
      {alert.countries?.length>0 && (
        <div className="mt-2 flex gap-1 flex-wrap">
          {alert.countries.map(c=>(
            <span key={c} className="bg-blue-900/30 text-blue-300 px-2 py-0.5 rounded text-xs">{c}</span>
          ))}
        </div>
      )}
    </div>
  );
}
