// The World in One Day — news-image-20261128 entry for make.fun.
//
// This program copies the front-page image drawn by draw.py (entry.png,
// sitting next to this file) into the grader's output folder. It uses only
// the Node standard library, needs no network, and writes the same bytes
// on every run: a plain file copy.
//
// Run it locally like the grader does:
//   MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const here = fileURLToPath(new URL('.', import.meta.url));
const source = join(here, 'entry.png');

mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, 'entry.png'));

// Local sanity check: the gate refuses pictures over 1 MiB, so say so on
// stderr instead of failing silently if the image ever grows past it.
const bytes = statSync(source).size;
if (bytes > 1048576) {
  console.error(`main.ts: entry.png is ${bytes} bytes, over the 1048576-byte cap`);
}
