"use client";
import { motion } from "framer-motion";
import { Check, Circle } from "lucide-react";
import { developmentModules } from "../data/developmentStatus";
import { StatusBadge } from "./StatusBadge";
import { SafeLink } from "./SafeLink";

export function DevelopmentStatus(){return <section className="subsection"><div className="subsection-heading"><span className="kicker">RELEASE ROADMAP</span><h2>Current Development Status</h2><p>Implemented capability, active development, and planned architecture are shown separately.</p></div><div className="development-grid development-grid-four">{developmentModules.map((module,index)=><SafeLink href={module.href} key={module.name} className="development-link" aria-label={`Open ${module.name}`}><motion.article className="development-card" initial={{opacity:0,y:14}} whileInView={{opacity:1,y:0}} viewport={{once:true}} transition={{delay:index*.07}} whileHover={{y:-3}}><div className="development-card-head"><h3>{module.name}</h3><StatusBadge tone={module.tone}>{module.status}</StatusBadge></div><p>{module.description}</p><ul>{module.items.map(item=><li key={item}>{module.tone==="complete"?<Check size={14}/>:<Circle size={8}/>}<span>{item}</span></li>)}</ul></motion.article></SafeLink>)}</div></section>}
