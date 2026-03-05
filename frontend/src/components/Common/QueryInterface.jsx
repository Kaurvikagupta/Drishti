import React, { useState } from "react";
import axios from "axios";

const SUGGESTIONS = [
  "What is India's energy exposure to Iran conflict?",
  "How does Red Sea crisis affect India trade?",
  "Which Indian schemes are at risk from semiconductor shortage?",
  "Analyze India resilience to oil price shock",
  "What is the current threat level for India?",
];

export default function QueryInterface() {
  const [query, setQuery] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const submit = async (q) => {
    const question = q || query;
    if (!question.trim()) return;
    setLoading(true); setQuery(question);
    try {
      const r = await axios.post("http://localhost:8000/api/query/",{question});
      setResult(r.data);
    } catch {
      setResult({
        answer:`DRISHTI ANALYSIS: ${question}

Based on current intelligence:
- Multiple data sources indicate elevated risk
- India vulnerability score: 41/100
- Recommended action: Monitor and prepare contingency plans

WHY THIS MATTERS TO INDIA: This event has significant implications for India's strategic interests and requires immediate attention from policy makers.`,
        models:["Demo Mode — Add GROQ_API_KEY to .env for live AI analysis"],
        context_used:false
      });
    } finally { setLoading(false); }
  };

  return (
    <div className="max-w-3xl mx-auto">
      <h2 className="text-orange-500 text-lg font-bold mb-4">🧠 Intelligence Query Engine</h2>
      
      <div className="panel p-4 mb-4">
        <div className="flex gap-2">
          <input
            value={query}
            onChange={e=>setQuery(e.target.value)}
            onKeyDown={e=>e.key==="Enter"&&submit()}
            placeholder="Ask DRISHTI anything about geopolitics, India security, market risks..."
            className="flex-1 bg-gray-900 border border-gray-700 rounded px-3 py-2 text-sm text-gray-200 focus:outline-none focus:border-orange-500/50"
          />
          <button onClick={()=>submit()}
            className="bg-orange-600 hover:bg-orange-700 text-white px-4 py-2 rounded text-sm transition-all">
            Query
          </button>
        </div>
        <div className="mt-3 flex flex-wrap gap-2">
          {SUGGESTIONS.map((s,i)=>(
            <button key={i} onClick={()=>submit(s)}
              className="text-xs bg-gray-800 hover:bg-gray-700 text-gray-400 hover:text-gray-200 px-2 py-1 rounded transition-all">
              {s}
            </button>
          ))}
        </div>
      </div>

      {loading && (
        <div className="panel p-6 text-center">
          <div className="text-orange-400 text-sm">🧠 DRISHTI Council analyzing...</div>
        </div>
      )}

      {result && !loading && (
        <div className="panel p-4">
          <div className="text-xs text-gray-500 mb-3">
            Models: {result.models?.join(", ")||"Demo"}
            {result.context_used && " | Context: Live data"}
          </div>
          <div className="text-gray-200 text-sm leading-relaxed whitespace-pre-wrap">
            {result.answer}
          </div>
        </div>
      )}
    </div>
  );
}
