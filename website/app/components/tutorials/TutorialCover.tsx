import Image from "next/image";

const realCovers: Record<string, {src:string; label:string; detail:string}> = {
  "read-netcdf": {src:"/images/real-data/noaa-sst-thermal.png",label:"NOAA OISST v2.1",detail:"NetCDF → temperature field"},
  "raster-map": {src:"/images/real-data/noaa-sst-thermal.png",label:"NOAA OISST v2.1",detail:"Raster map / thermal"},
  "raster-contour-overlay": {src:"/images/real-data/earthscope-dvs-vik.png",label:"EarthScope ASIA2024",detail:"Raster + contour / 110 km"},
  "map-context": {src:"/images/real-data/noaa-sst-navia.png",label:"NOAA OISST v2.1",detail:"Coastlines / coordinates"},
  "cns-colormap": {src:"/images/real-data/noaa-anomaly-cns-c04.png",label:"NOAA OISST v2.1",detail:"Project-curated C04"},
  "natural-language-taskspec": {src:"/images/real-data/noaa-anomaly-vik.png",label:"NOAA OISST v2.1",detail:"Prompt → mapped result"},
  "first-visualization": {src:"/images/real-data/noaa-sst-thermal.png",label:"NOAA OISST v2.1",detail:"First scientific map"},
  "natural-language-scientific-figure": {src:"/images/real-data/noaa-japan-vik.png",label:"NOAA OISST v2.1",detail:"Prompt → figure"},
  "refine-figure": {src:"/images/real-data/earthscope-dvs-vik.png",label:"EarthScope ASIA2024",detail:"Revision-ready figure"},
};

export function TutorialCover({slug,large=false}:{slug:string;large?:boolean}) {
  const cover=realCovers[slug];
  if (!cover) return null;
  return <div className={`tutorial-real-cover ${large?"large":""}`}><Image src={cover.src} width={1701} height={1727} alt={`${cover.label}: ${cover.detail}`} sizes={large?"(max-width: 620px) 100vw, 400px":"(max-width: 620px) 100vw, 33vw"}/><div className="tutorial-cover-caption"><span>REAL FIGURE / {cover.label}</span><strong>{cover.detail}</strong></div></div>;
}
