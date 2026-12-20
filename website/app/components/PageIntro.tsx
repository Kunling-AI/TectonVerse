"use client"; import {motion} from "framer-motion";
export function PageIntro({kicker,title,accent,description}:{kicker:string,title:string,accent?:string,description:string}){return <motion.div className="page-intro" initial={{opacity:0,y:15}} animate={{opacity:1,y:0}}><span className="kicker">{kicker}</span><h1>{title}{accent&&<> <em>{accent}</em></>}</h1><p>{description}</p></motion.div>}
