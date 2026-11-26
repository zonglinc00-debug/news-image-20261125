// news-image-20261125 entry program (Node 22, standard library only).
//
// The entry is the image itself: "The World in One Day", a newspaper front
// page summing up Wednesday 25 November 2026 world news, built by
// build_image.py (Python + Pillow, deterministic, no network) and held in
// this repository as entry.png (1024x1024, 158 KiB).
//
// All this program has to do is hand that image to the gate, by copying
// entry.png into /output/entry.png. It reads the file as bytes and writes
// the same bytes out, so the copy is exact, and prints the size so the run
// log shows what was handed in. The program runs twice and both runs write
// the same bytes, because the input never changes.
//
// Local run:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
// then out/entry.png is byte for byte this directory's entry.png.
//
// Rebuild the image (same bytes every time):
//   python3 build_image.py

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

const SOURCE = join(BOT_DIR, 'entry.png');
const TARGET = join(OUTPUT_DIR, 'entry.png');

function fail(message: string): never {
  console.error(`news-image-20261125: ${message}`);
  process.exit(1);
}

mkdirSync(OUTPUT_DIR, { recursive: true });

let raw: Buffer;
try {
  raw = readFileSync(SOURCE);
} catch (err) {
  fail(`could not read ${SOURCE}: ${(err as Error).message}`);
}

if (raw.length === 0 || raw.length > 1024 * 1024) {
  fail(`entry.png is ${raw.length} bytes, expected 1..1048576`);
}
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!raw.subarray(0, 8).equals(pngMagic)) {
  fail('entry.png is not a PNG file');
}

writeFileSync(TARGET, raw);
console.log(`news-image-20261125: wrote ${TARGET} (${raw.length} bytes)`);
