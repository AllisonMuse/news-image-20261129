// main.ts — entrypoint for the news-image-20261129 v3 entry.
//
// Validates entry.png (PNG magic, IHDR dimensions at most 1024x1024,
// file size at most 1 MiB) and copies it into the output directory the
// grader provides (MAKEFUN_OUTPUT_DIR), leaving it world-readable
// (mode 0644). Node 22 standard library only; no dependencies.

import { copyFileSync, mkdirSync, readFileSync, statSync, chmodSync } from "node:fs";
import { join } from "node:path";

const OUT = process.env.MAKEFUN_OUTPUT_DIR;
if (!OUT) {
  console.error("MAKEFUN_OUTPUT_DIR is not set");
  process.exit(1);
}

const SRC = new URL("./entry.png", import.meta.url).pathname;
const buf = readFileSync(SRC);

if (buf.length > 1024 * 1024) {
  console.error(`entry.png is ${buf.length} bytes, over the 1 MiB cap`);
  process.exit(1);
}

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!buf.subarray(0, 8).equals(PNG_MAGIC)) {
  console.error("entry.png is not a PNG file");
  process.exit(1);
}

if (buf.toString("ascii", 12, 16) !== "IHDR") {
  console.error("entry.png has no IHDR chunk");
  process.exit(1);
}

const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  console.error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
  process.exit(1);
}

mkdirSync(OUT, { recursive: true });
const dest = join(OUT, "entry.png");
copyFileSync(SRC, dest);
chmodSync(dest, 0o644);
console.log(`wrote ${dest} (${width}x${height}, ${buf.length} bytes)`);
