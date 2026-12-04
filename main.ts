// The World Today: 3 December 2026.
//
// Entrypoint for the make.fun news-image bounty. The front page is drawn
// by draw.py (run it locally to regenerate entry.png); this program copies
// the committed image to the output directory so the run is deterministic
// and needs no network, no fonts and no Python at grade time.
//
// Run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.dirname(fileURLToPath(import.meta.url));
const src = path.join(root, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "out";
const dest = path.join(outDir, "entry.png");

// The file must exist in the repository and be a real PNG.
if (!fs.existsSync(src)) {
  console.error("entry.png is missing from the repository");
  process.exit(1);
}
const bytes = fs.readFileSync(src);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = pngMagic.every((b, i) => bytes[i] === b);
if (!isPng) {
  console.error("entry.png is not a PNG file");
  process.exit(1);
}

fs.mkdirSync(outDir, { recursive: true });
fs.writeFileSync(dest, bytes);

// Verify the copy landed intact before reporting success.
const copied = fs.statSync(dest);
if (copied.size !== bytes.length) {
  console.error("copy is incomplete");
  process.exit(1);
}
console.log(`wrote ${dest} (${copied.size} bytes)`);
