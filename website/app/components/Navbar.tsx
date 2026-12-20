"use client";
import Image from "next/image";
import {usePathname} from "next/navigation";
import {ArrowUpRight,Menu,X} from "lucide-react";
import {useState} from "react";
import {SafeLink as Link} from "./SafeLink";
const links=[["/","Overview"],["/gallery","Figure atlas"],["/visual","Color & maps"],["/framework","Framework"],["/tutorials","Tutorials"],["/docs","Methods"]];
const githubUrl="https://github.com/Kunling-AI/TectonVerse/tree/main";
export function Navbar(){const path=usePathname();const[open,setOpen]=useState(false);return <header className="nav"><div className="nav-inner"><Link className="brand" href="/" aria-label="TectonVerse home"><Image src="/tectonverse-logo.svg" width={240} height={64} alt="TectonVerse"/></Link><nav className={open?"nav-links open":"nav-links"} aria-label="Primary navigation">{links.map(([href,label])=>{const active=path===href||(href!=="/"&&path.startsWith(`${href}/`));return <Link onClick={()=>setOpen(false)} className={active?"active":""} key={href} href={href}>{label}</Link>})}</nav><div className="nav-actions"><a className="nav-ai-launch" href="https://tectonverse-ai.streamlit.app/" target="_blank" rel="noopener noreferrer" title="Open the public Streamlit research prototype">Open AI app <ArrowUpRight size={15}/></a><a className="github" href={githubUrl} target="_blank" rel="noopener noreferrer">Source code <ArrowUpRight size={15}/></a></div><button className="menu" onClick={()=>setOpen(!open)} aria-label="Toggle navigation" aria-expanded={open}>{open?<X/>:<Menu/>}</button></div></header>}
