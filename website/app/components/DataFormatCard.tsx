"use client";
import { motion } from "framer-motion";
import type { LucideIcon } from "lucide-react";
import { Check } from "lucide-react";
import { StatusBadge } from "./StatusBadge";

export function DataFormatCard({format,index}:{format:{icon:LucideIcon;name:string;status:string;tone:string;backend:string;description:string;capabilities:string[];uses?:string[];note?:string};index:number}){const Icon=format.icon;return <motion.article className="data-format-card" initial={{opacity:0,y:14}} whileInView={{opacity:1,y:0}} viewport={{once:true}} transition={{delay:index*.06}} whileHover={{y:-3}}><div className="format-card-head"><div className="icon-box"><Icon size={22}/></div><StatusBadge tone={format.tone}>{format.status}</StatusBadge></div><h3>{format.name}</h3><p>{format.description}</p><div className="backend-line"><span>BACKEND</span><b>{format.backend}</b></div><FormatList label="CURRENT CAPABILITIES" items={format.capabilities}/>{format.uses&&<FormatList label="TYPICAL USE" items={format.uses}/>} {format.note&&<div className="format-note">{format.note}</div>}</motion.article>}
function FormatList({label,items}:{label:string;items:string[]}){return <div className="format-list"><b>{label}</b><ul>{items.map(item=><li key={item}><Check size={12}/>{item}</li>)}</ul></div>}
