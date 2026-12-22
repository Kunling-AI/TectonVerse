"use client";
import { motion } from "framer-motion";
import { schemaFields } from "../data/dataFormats";
export function TectonDataSchema(){return <div className="schema-grid">{schemaFields.map(([name,description],index)=><motion.div className="schema-field" key={name} initial={{opacity:0,y:8}} whileInView={{opacity:1,y:0}} viewport={{once:true}} transition={{delay:index*.035}}><code>{name}</code><span>{description}</span></motion.div>)}</div>}
