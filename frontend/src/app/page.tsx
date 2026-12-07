"use client";
import { useState } from 'react';

export default function Home() {
  const [mode, setMode] = useState<'ai' | 'director'>('ai');
  const [topic, setTopic] = useState('');
  const [script, setScript] = useState('');
  const [status, setStatus] = useState<'idle' | 'generating' | 'done'>('idle');
  const [videoUrl, setVideoUrl] = useState<string | null>(null);

  const handleGenerateAI = async () => {
    setStatus('generating');
    try {
      // In a real production app, this would poll the backend for status.
      // For now, we simulate the wait time (the backend is running synchronously in the background task).
      const res = await fetch('http://localhost:8000/api/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ topic: topic || "Latest Tech News" })
      });
      const data = await res.json();
      
      // Artificial delay for UI purposes (actual generation takes a few minutes)
      setTimeout(() => {
        setVideoUrl(`http://localhost:8000${data.video_url}`);
        setStatus('done');
      }, 5000); // 5 seconds for local demo feel
      
    } catch (err) {
      console.error(err);
      setStatus('idle');
    }
  };

  const handleGenerateDirector = () => {
    alert("Director Mode backend is still being built! Use AI Mode for now.");
  };

  return (
    <div className="min-h-screen bg-gray-950 text-white p-8 font-sans selection:bg-purple-500 selection:text-white">
      <div className="max-w-4xl mx-auto">
        <header className="mb-12 text-center">
          <h1 className="text-5xl font-extrabold bg-clip-text text-transparent bg-gradient-to-r from-purple-400 to-pink-600 mb-4">
            AutoReel Studio
          </h1>
          <p className="text-gray-400 text-lg">The AI Director that builds viral videos from scratch.</p>
        </header>

        <div className="bg-gray-900 border border-gray-800 rounded-2xl p-2 mb-8 flex justify-center max-w-sm mx-auto">
          <button 
            onClick={() => setMode('ai')}
            className={`flex-1 py-2 rounded-xl text-sm font-semibold transition-all ${mode === 'ai' ? 'bg-purple-600 shadow-lg shadow-purple-500/30' : 'text-gray-400 hover:text-white'}`}
          >
            🤖 AI Auto-Pilot
          </button>
          <button 
            onClick={() => setMode('director')}
            className={`flex-1 py-2 rounded-xl text-sm font-semibold transition-all ${mode === 'director' ? 'bg-purple-600 shadow-lg shadow-purple-500/30' : 'text-gray-400 hover:text-white'}`}
          >
            🎬 Director Mode
          </button>
        </div>

        <main className="grid grid-cols-1 md:grid-cols-2 gap-8">
          {/* Controls Column */}
          <div className="bg-gray-900 border border-gray-800 p-8 rounded-3xl shadow-2xl">
            {mode === 'ai' ? (
              <div className="space-y-6">
                <div>
                  <label className="block text-sm font-medium text-gray-400 mb-2">Video Topic (or leave blank for trending news)</label>
                  <input 
                    type="text"
                    value={topic}
                    onChange={(e) => setTopic(e.target.value)}
                    placeholder="e.g. Elon Musk's new AI robot"
                    className="w-full bg-gray-950 border border-gray-800 rounded-xl px-4 py-3 text-white focus:outline-none focus:ring-2 focus:ring-purple-500 transition-all"
                  />
                </div>
                
                <button 
                  onClick={handleGenerateAI}
                  disabled={status === 'generating'}
                  className="w-full bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-500 hover:to-pink-500 text-white font-bold py-4 rounded-xl transition-all shadow-lg shadow-purple-500/20 disabled:opacity-50"
                >
                  {status === 'generating' ? '✨ Generating Magic...' : 'Generate AI Reel'}
                </button>
              </div>
            ) : (
              <div className="space-y-6">
                <div>
                  <label className="block text-sm font-medium text-gray-400 mb-2">Paste Your Custom Script</label>
                  <textarea 
                    value={script}
                    onChange={(e) => setScript(e.target.value)}
                    placeholder="Write the exact script here..."
                    rows={6}
                    className="w-full bg-gray-950 border border-gray-800 rounded-xl px-4 py-3 text-white focus:outline-none focus:ring-2 focus:ring-purple-500 transition-all resize-none"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-400 mb-2">Custom Background Videos</label>
                  <input type="file" multiple className="block w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-xl file:border-0 file:text-sm file:font-semibold file:bg-gray-800 file:text-white hover:file:bg-gray-700 transition-all" />
                </div>
                <button 
                  onClick={handleGenerateDirector}
                  className="w-full bg-gray-800 hover:bg-gray-700 text-white font-bold py-4 rounded-xl transition-all"
                >
                  Render Custom Reel
                </button>
              </div>
            )}
          </div>

          {/* Preview Column */}
          <div className="bg-gray-900 border border-gray-800 rounded-3xl flex flex-col items-center justify-center min-h-[500px] shadow-2xl relative overflow-hidden p-4">
             {status === 'idle' && !videoUrl && (
               <div className="text-gray-500 flex flex-col items-center">
                 <svg className="w-16 h-16 mb-4 opacity-20" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z" /></svg>
                 <p>Video Preview will appear here</p>
               </div>
             )}
             
             {status === 'generating' && (
               <div className="text-purple-400 flex flex-col items-center animate-pulse">
                 <div className="w-12 h-12 border-4 border-purple-500 border-t-transparent rounded-full animate-spin mb-4"></div>
                 <p className="font-semibold">Writing script... Downloading B-Roll...</p>
                 <p className="text-sm text-gray-500 mt-2 text-center max-w-xs">This takes about 3-4 minutes depending on your hardware.</p>
               </div>
             )}

             {status === 'done' && videoUrl && (
               <div className="w-full h-full flex items-center justify-center bg-black rounded-2xl overflow-hidden shadow-2xl border border-gray-800">
                  <video 
                    src={videoUrl} 
                    controls 
                    autoPlay 
                    className="h-full object-contain max-h-[600px]"
                  />
               </div>
             )}
          </div>
        </main>
      </div>
    </div>
  );
}
