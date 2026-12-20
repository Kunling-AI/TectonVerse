"use client";
import { Check, Copy } from "lucide-react";
import { useState } from "react";

export function CodeSnippet({code,label="PYTHON"}:{code:string;label?:string}){const[copied,setCopied]=useState(false);return <div className="code-snippet"><div className="code-snippet-bar"><span>{label}</span><button onClick={()=>{navigator.clipboard?.writeText(code);setCopied(true);setTimeout(()=>setCopied(false),1200)}} aria-label="Copy code">{copied?<Check size={14}/>:<Copy size={14}/>} {copied?"Copied":"Copy"}</button></div><pre><code>{code}</code></pre></div>}
