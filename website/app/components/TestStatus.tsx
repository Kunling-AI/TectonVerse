"use client";
import { motion } from "framer-motion";
import { CheckCircle2, FlaskConical } from "lucide-react";
const readers=["NetCDF Reader","CSV Reader","HDF5 Reader","VTK Reader"];
export function TestStatus(){return <motion.div className="test-status" initial={{opacity:0,y:12}} whileInView={{opacity:1,y:0}} viewport={{once:true}}><div className="test-intro"><FlaskConical size={24}/><div><h3>Tested and Reproducible</h3><p>The backend test suite covers readers, palette selection, rendering, revision behavior and map workflow components.</p></div></div><div className="test-results">{readers.map(reader=><div key={reader}><span>{reader}</span><b><CheckCircle2 size={15}/>PASSED</b></div>)}</div><div className="test-total"><span>pytest validation</span><b>71 backend tests passed in the latest local run</b></div></motion.div>}
