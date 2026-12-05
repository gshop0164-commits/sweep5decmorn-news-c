// Kronologi — 5 December 2026 (Node 22, standard library only).
// The entry image is the entry.png beside this file; the program copies it
// to /output/entry.png. The gate takes a whole PNG or JPEG of at most 1 MiB
// and 1024 by 1024 pixels, and the judge sees exactly the bytes copied.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);

mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, 'entry.png'));

// Local sanity check: the gate refuses a picture past 1 MiB or 1024x1024,
// so report it on stderr here instead of finding out at submit time.
// Keep the limits as named constants so the gate values live in one place.
const MAX_BYTES = 1048576;
const MAX_DIMENSION = 1024;
const bytes = statSync(src).size;
const head = readFileSync(src).subarray(0, 32);
const isPng =
  head.length >= 24 &&
  [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a].every((v, i) => head[i] === v) &&
  head.toString('ascii', 12, 16) === 'IHDR';
if (!isPng) {
  console.error('main.ts: entry.png is not a readable PNG');
} else {
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (bytes > MAX_BYTES) console.error(`main.ts: entry.png is ${bytes.toLocaleString('en-US')} bytes (max ${MAX_BYTES.toLocaleString('en-US')})`);
  if (width > MAX_DIMENSION || height > MAX_DIMENSION) console.error(`main.ts: entry.png is ${width}x${height} pixels (max ${MAX_DIMENSION}x${MAX_DIMENSION})`);
  console.log(`main.ts: copied entry.png (${bytes.toLocaleString('en-US')} bytes, ${width}x${height})`);
}
