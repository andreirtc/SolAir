import { readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const publicDir = resolve(here, "../public");
const srcPath = resolve(publicDir, "SOLAIR_OPS_HUB.html");
const outPath = resolve(publicDir, "downloads/SOLTRIKE_OPS_HUB_SHAREABLE.html");

let html = readFileSync(srcPath, "utf8");

// 1. Inline local self-hosted WOFF2 fonts
html = html.replace(/url\(['"]?(fonts\/[^'")]+)['"]?\)/g, (match, relPath) => {
  const full = resolve(publicDir, relPath);
  if (!existsSync(full)) return match;
  const b64 = readFileSync(full).toString("base64");
  return `url('data:font/woff2;base64,${b64}')`;
});

// 2. Collect every referenced ops-visuals/*.png once (deduplicated)
const refs = new Set();
for (const m of html.matchAll(/ops-visuals\/[A-Za-z0-9_.-]+\.png/g)) {
  refs.add(m[0]);
}

const assetMap = {};
for (const rel of refs) {
  const full = resolve(publicDir, rel);
  if (!existsSync(full)) {
    throw new Error(`Missing visual asset referenced in Ops Hub: ${rel}`);
  }
  assetMap[rel] = `data:image/png;base64,${readFileSync(full).toString("base64")}`;
}

const marker = "/*__INLINE_ASSETS__*/{}";
if (!html.includes(marker)) {
  throw new Error("Could not find INLINE_ASSETS marker in SOLAIR_OPS_HUB.html");
}
html = html.replace(marker, JSON.stringify(assetMap));

mkdirSync(dirname(outPath), { recursive: true });
writeFileSync(outPath, html, "utf8");

const mb = (Buffer.byteLength(html, "utf8") / (1024 * 1024)).toFixed(2);
console.log(`Built ${outPath} (${refs.size} visuals + 2 fonts embedded, ${mb} MB)`);
