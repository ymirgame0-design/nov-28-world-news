// news-image-20261129 — "29 November 2026: war, oil, ballots".
// Program contract: write one PNG to /output/entry.png and nothing else.
// The picture is drawn outside the grader (art/make.py, Python + Pillow) and
// committed here as entry.png; this program only places those exact bytes, so
// both grader runs produce the same file. Standard library only, no network.

import { closeSync, copyFileSync, mkdirSync, openSync, readSync, statSync } from 'node:fs';
import { join } from 'node:path';

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const SRC = new URL('./entry.png', import.meta.url);
const DEST = join(OUT_DIR, 'entry.png');

// The gate's ceiling for this competition: 1 MiB, 1024x1024 pixels.
const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;

function pngSide(bytes: Uint8Array): { w: number; h: number } | null {
  if (bytes.length < 24) return null;
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (!sig.every((v, i) => bytes[i] === v)) return null;
  const be32 = (at: number) =>
    ((bytes[at]! << 24) | (bytes[at + 1]! << 16) | (bytes[at + 2]! << 8) | bytes[at + 3]!) >>> 0;
  return { w: be32(16), h: be32(20) };
}

function main(): void {
  mkdirSync(OUT_DIR, { recursive: true });
  copyFileSync(SRC, DEST);

  const size = statSync(DEST).size;
  if (size > MAX_BYTES) throw new Error(`entry.png is ${size} bytes (max ${MAX_BYTES})`);
  const bytes = new Uint8Array(24);
  const fd = openSync(DEST, 'r');
  try {
    readSync(fd, bytes, 0, 24, 0);
  } finally {
    closeSync(fd);
  }
  const side = pngSide(bytes);
  if (!side) throw new Error('entry.png is not a PNG');
  if (side.w > MAX_SIDE || side.h > MAX_SIDE) throw new Error(`entry.png is ${side.w}x${side.h}`);
  console.log(`wrote ${DEST} (${size} bytes, ${side.w}x${side.h})`);
}

main();
