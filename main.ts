// main.ts — entrypoint for the news-image-20261129 entry.
//
// Validates entry.png (a real PNG, at most 1 MiB, at most 1024x1024)
// and copies it into the output directory the grader provides via
// MAKEFUN_OUTPUT_DIR, leaving it world-readable (mode 0644).
// Node 22, standard library only — no dependencies.

import { chmodSync, copyFileSync, existsSync, mkdirSync, readFileSync,
  statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a,
  0x1a, 0x0a]);
const MAX_BYTES = 1024 * 1024;
const MAX_SIDE = 1024;

function fail(message: string): never {
  console.error(`main.ts: ${message}`);
  process.exit(1);
}

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");

if (!existsSync(src)) {
  fail("entry.png not found next to main.ts");
}

const bytes = readFileSync(src);
if (bytes.length > MAX_BYTES) {
  fail(`entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
}
if (bytes.length < 33 || !bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  fail("entry.png is not a PNG file");
}

// IHDR chunk: length (4) + "IHDR" (4) + width (4, big-endian)
// + height (4, big-endian), starting at byte 8.
if (bytes.subarray(12, 16).toString("ascii") !== "IHDR") {
  fail("entry.png has no IHDR chunk");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > MAX_SIDE || height > MAX_SIDE) {
  fail(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
}
if (width === 0 || height === 0) {
  fail("entry.png has a zero dimension");
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  fail("MAKEFUN_OUTPUT_DIR is not set");
}
mkdirSync(outDir, { recursive: true });

const dest = join(outDir, "entry.png");
copyFileSync(src, dest);
chmodSync(dest, 0o644);

const written = statSync(dest);
console.log(`ok: entry.png ${width}x${height}, ${written.size} bytes ` +
  `-> ${dest}`);
