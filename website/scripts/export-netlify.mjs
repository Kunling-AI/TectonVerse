import { cp, mkdir, readFile, rm, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const root = fileURLToPath(new URL("../", import.meta.url));
const output = join(root, "netlify-dist");
const { default: worker } = await import(new URL("../dist/server/index.js", import.meta.url));
const tutorialSource = await readFile(join(root, "app/data/tutorials.ts"), "utf8");
const tutorialSlugs = [...tutorialSource.matchAll(/\bslug:\s*"([^"]+)"/g)].map((match) => match[1]);
const paths = [
  "/", "/gallery", "/visual", "/framework", "/tutorials", "/docs",
  "/analysis", "/data", "/process",
  ...tutorialSlugs.map((slug) => `/tutorials/${slug}`),
];

await rm(output, { recursive: true, force: true });
await mkdir(output, { recursive: true });
await cp(join(root, "dist/client"), output, { recursive: true });

for (const path of paths) {
  const response = await worker.fetch(
    new Request(`http://localhost${path}`, { headers: { accept: "text/html" } }),
    { ASSETS: { fetch: async () => new Response("Not found", { status: 404 }) } },
    { waitUntil() {}, passThroughOnException() {} },
  );
  if (response.status !== 200) throw new Error(`${path}: HTTP ${response.status}`);
  const html = await response.text();
  if (html.includes("/_next/image?")) throw new Error(`${path}: dynamic image URL remains`);
  const destination = join(output, path, "index.html");
  await mkdir(join(output, path), { recursive: true });
  await writeFile(destination, html);
  console.log(`${path} → ${destination}`);
}

await writeFile(join(output, "_redirects"), "/_next/image  /404.html  404\n");
console.log(`Exported ${paths.length} pages to ${output}`);
