import { mkdir, writeFile } from "node:fs/promises";
import { dirname, join } from "node:path";

const origin = process.env.EXPORT_ORIGIN || "http://127.0.0.1:3000";
const output = "/private/tmp/tectonverse-netlify";
const routes = ["/", "/framework", "/data", "/process", "/visual", "/gallery", "/tutorials", "/docs"];
const assets = new Set();

async function save(urlPath, targetPath) {
  const headers = process.env.SITES_BYPASS_TOKEN
    ? { "OAI-Sites-Authorization": process.env.SITES_BYPASS_TOKEN }
    : {};
  const response = await fetch(`${origin}${urlPath}`, { headers });
  if (!response.ok) throw new Error(`${response.status} ${urlPath}`);
  const body = Buffer.from(await response.arrayBuffer());
  await mkdir(dirname(targetPath), { recursive: true });
  await writeFile(targetPath, body);
  return body.toString("utf8");
}

for (const route of routes) {
  const target = route === "/" ? "index.html" : `${route.slice(1)}/index.html`;
  const html = await save(route, join(output, target));
  for (const match of html.matchAll(/(?:src|href)=["'](\/_next\/[^"']+)["']/g)) assets.add(match[1]);
}

for (const asset of assets) {
  await save(asset, join(output, asset.slice(1)));
}

console.log(output);
