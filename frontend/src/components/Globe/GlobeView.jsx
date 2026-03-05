import React, { useRef, useEffect, useState } from "react";

// Simplified 2D globe visualization (Cesium requires paid token for production)
// Replace with Cesium when CesiumIon token available
export default function GlobeView({ alerts = [], layer = "risk" }) {
  const canvasRef = useRef(null);
  const [hovered, setHovered] = useState(null);

  const countries = [
    {name:"Iran",x:62,y:35,risk:78,size:12,color:"#ff4444"},
    {name:"Russia",x:70,y:20,risk:85,size:16,color:"#ff2222"},
    {name:"Pakistan",x:65,y:38,risk:62,size:10,color:"#ff8800"},
    {name:"China",x:78,y:32,risk:55,size:14,color:"#ffaa00"},
    {name:"Yemen",x:54,y:45,risk:80,size:8,color:"#ff3300"},
    {name:"Israel",x:52,y:36,risk:72,size:8,color:"#ff6600"},
    {name:"Ukraine",x:55,y:22,risk:88,size:10,color:"#ff1100"},
    {name:"India",x:68,y:42,risk:20,size:14,color:"#ff9933"},
    {name:"USA",x:20,y:30,risk:18,size:16,color:"#00cc66"},
    {name:"UAE",x:58,y:43,risk:20,size:8,color:"#00cc66"},
  ];

  const straits = [
    {name:"Hormuz",x:61,y:43,status:"elevated"},
    {name:"Malacca",x:81,y:53,status:"normal"},
    {name:"Bab-el-Mandeb",x:55,y:50,status:"high_risk"},
  ];

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    const W = canvas.width, H = canvas.height;

    // Draw background
    const grad = ctx.createRadialGradient(W/2,H/2,50,W/2,H/2,W/2);
    grad.addColorStop(0,"#0a1f55");
    grad.addColorStop(0.5,"#050c1a");
    grad.addColorStop(1,"#020810");
    ctx.fillStyle = grad;
    ctx.fillRect(0,0,W,H);

    // Draw grid
    ctx.strokeStyle = "rgba(0,255,136,0.05)";
    ctx.lineWidth = 0.5;
    for(let i=0;i<10;i++){
      ctx.beginPath();
      ctx.moveTo(W*i/10,0); ctx.lineTo(W*i/10,H); ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(0,H*i/10); ctx.lineTo(W,H*i/10); ctx.stroke();
    }

    // Draw countries
    countries.forEach(c => {
      const cx = W*c.x/100, cy = H*c.y/100;
      const r = c.size;
      
      // Glow
      const glow = ctx.createRadialGradient(cx,cy,0,cx,cy,r*2.5);
      glow.addColorStop(0, c.color+"88");
      glow.addColorStop(1, "transparent");
      ctx.fillStyle = glow;
      ctx.beginPath();
      ctx.arc(cx,cy,r*2.5,0,Math.PI*2);
      ctx.fill();

      // Dot
      ctx.fillStyle = c.color;
      ctx.beginPath();
      ctx.arc(cx,cy,r/2,0,Math.PI*2);
      ctx.fill();

      // Label
      ctx.fillStyle = "#cccccc";
      ctx.font = "10px monospace";
      ctx.fillText(c.name, cx+r/2+2, cy-r/2);
      
      // Risk score
      ctx.fillStyle = c.color;
      ctx.font = "bold 9px monospace";
      ctx.fillText(`${c.risk}`, cx+r/2+2, cy+5);
    });

    // Draw shipping lanes
    ctx.setLineDash([4,4]);
    ctx.lineWidth = 1;
    [
      {from:[61,43],to:[54,50],color:"#ff4444"},  // Hormuz-Bab
      {from:[54,50],to:[52,36],color:"#ff8800"},  // Bab-Suez
      {from:[68,42],to:[61,43],color:"#00ccff"},  // India-Hormuz
      {from:[68,42],to:[81,53],color:"#00ccff"},  // India-Malacca
    ].forEach(lane => {
      ctx.strokeStyle = lane.color+"88";
      ctx.beginPath();
      ctx.moveTo(W*lane.from[0]/100, H*lane.from[1]/100);
      ctx.lineTo(W*lane.to[0]/100, H*lane.to[1]/100);
      ctx.stroke();
    });
    ctx.setLineDash([]);

    // Strait markers
    straits.forEach(s => {
      const sx = W*s.x/100, sy = H*s.y/100;
      const color = s.status==="high_risk"?"#ff2222":s.status==="elevated"?"#ff8800":"#00cc66";
      ctx.fillStyle = color;
      ctx.beginPath();
      ctx.arc(sx,sy,5,0,Math.PI*2);
      ctx.fill();
      ctx.strokeStyle = color+"44";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.arc(sx,sy,10,0,Math.PI*2);
      ctx.stroke();
    });

    // India highlight
    ctx.strokeStyle = "#ff9933";
    ctx.lineWidth = 2;
    ctx.setLineDash([2,2]);
    ctx.beginPath();
    ctx.arc(W*68/100, H*42/100, 20, 0, Math.PI*2);
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = "#ff9933";
    ctx.font = "bold 11px monospace";
    ctx.fillText("🇮🇳 INDIA", W*68/100-15, H*42/100+35);

    // Layer label
    ctx.fillStyle = "rgba(0,255,136,0.6)";
    ctx.font = "11px monospace";
    ctx.fillText(`Layer: ${layer.toUpperCase()}`, 10, H-10);

  }, [alerts, layer]);

  return (
    <div className="w-full h-full relative bg-space rounded overflow-hidden">
      <canvas
        ref={canvasRef}
        width={800} height={500}
        style={{width:"100%",height:"100%"}}
        className="block"
      />
      {/* Alert pins */}
      <div className="absolute top-2 right-2 text-xs text-gray-500">
        {alerts.length > 0 && <span className="text-green-400">● {alerts.length} active alerts</span>}
      </div>
      <div className="absolute bottom-12 left-1/2 -translate-x-1/2 text-xs text-orange-400/50">
        Strategic Globe — DRISHTI v5.3
      </div>
    </div>
  );
}
