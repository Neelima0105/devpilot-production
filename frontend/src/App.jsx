import React, {useState} from 'react';
import { createRoot } from 'react-dom/client';
function App(){
  const [request,setRequest]=useState('Create a FastAPI health check endpoint with pytest tests');
  const [project,setProject]=useState('demo_project');
  const [result,setResult]=useState(null);
  const run=async()=>{ const res=await fetch('http://127.0.0.1:8000/runs',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({request,project_name:project})}); setResult(await res.json()); };
  return <main style={{fontFamily:'Arial',padding:24,maxWidth:1000,margin:'auto'}}><h1>DevPilot Production Dashboard</h1><textarea style={{width:'100%',height:90}} value={request} onChange={e=>setRequest(e.target.value)} /><input style={{width:'100%',padding:8,marginTop:8}} value={project} onChange={e=>setProject(e.target.value)} /><button onClick={run} style={{marginTop:12,padding:'10px 16px'}}>Run Agents</button>{result && <section><h2>Score: {result.overall_score}</h2><h3>Generated Files</h3><pre>{JSON.stringify(result.generated_files,null,2)}</pre><h3>Trace</h3><pre>{JSON.stringify(result.trace,null,2)}</pre></section>}</main>
}
createRoot(document.getElementById('root')).render(<App/>);
