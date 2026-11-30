// main.ts — entrypoint for the news-image-20261129 v4 entry.
//
// Validates entry.png (a PNG of at most 1024x1024 pixels and at most
// 1 MiB) and copies it into the output directory the grader provides,
// leaving it world-readable (mode 0644). Node 22 standard library
// only; no third-party dependencies.

import { copyFileSync, mkdirSync, readFileSync, statSync, chmodSync } from "node:fs";
import { join } from "node:path";

const OUT = process.env.MAKEFUN_OUTPUT_DIR;
if (!OUT) {
  console.error("MAKEFUN_OUTPUT_DIR is not set");
  process.exit(1);
}

const SRC = join(import.meta.dirname, "entry.png");
const buf = readFileSync(SRC);

// PNG magic bytes.
if (buf[0] !== 0x89 || buf[1] !== 0x50 || buf[2] !== 0x4e || buf[3] !== 0x47) {
  console.error("entry.png is not a PNG file");
  process.exit(1);
}
// IHDR: width and height are big-endian uint32 at offsets 16 and 20.
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  console.error(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
  process.exit(1);
}
const size = statSync(SRC).size;
if (size > 1024 * 1024) {
  console.error(`entry.png is ${size} bytes, over the 1 MiB limit`);
  process.exit(1);
}

mkdirSync(OUT, { recursive: true });
const dest = join(OUT, "entry.png");
copyFileSync(SRC, dest);
chmodSync(dest, 0o644);
console.log(`copied entry.png (${width}x${height}, ${size} bytes) to ${dest}`);
