import Image from "next/image";

export function TutorialComparison({title,description,figures}:{title:string;description:string;figures:{src:string;name:string;note:string}[]}) {
  return <section className="tutorial-comparison"><div className="tutorial-comparison-head"><span className="atlas-kicker">EVIDENCE / RENDERED FROM REAL DATA</span><h2>{title}</h2><p>{description}</p></div><div className="tutorial-comparison-grid">{figures.map((figure,index)=><figure key={figure.src}><div className="tutorial-comparison-image"><Image src={figure.src} width={1701} height={1727} alt={`${figure.name}: ${figure.note}`} sizes="(max-width: 700px) 100vw, 33vw"/></div><figcaption><span>0{index+1} / {figure.name}</span><small>{figure.note}</small></figcaption></figure>)}</div></section>;
}
