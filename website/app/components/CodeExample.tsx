"use client";
import { Check, Copy } from "lucide-react";
import { useState } from "react";

export function CodeExample(){const[copied,setCopied]=useState(false);const code='import tectonverse as tecton\n\ndata = tecton.read(\n    "sample_data/sample.nc"\n)\n\ndata.summary()';return <div className="scientific-code"><div className="code-toolbar"><span>PYTHON</span><button onClick={()=>{navigator.clipboard?.writeText(code);setCopied(true);setTimeout(()=>setCopied(false),1200)}} aria-label="Copy code">{copied?<Check size={15}/>:<Copy size={15}/>} {copied?"Copied":"Copy"}</button></div><pre><code><span className="kw">import</span> tectonverse <span className="kw">as</span> tecton{"\n\n"}data = tecton.<span className="fn">read</span>({"\n"}    <span className="str">&quot;sample_data/sample.nc&quot;</span>{"\n"}){"\n\n"}data.<span className="fn">summary</span>()</code></pre></div>}
