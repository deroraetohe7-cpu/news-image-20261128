// "The World Dispatch" — one front-page image summing up the world news of
// Saturday 28 November 2026. The image is entry.png beside this file: it was
// drawn by draw_poster.py (Pillow, fixed text and layout, no network), and
// this program simply copies it to the grader's output directory.
//
// Run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// The copy is byte-for-byte, so two runs write identical bytes.

import { createHash } from 'node:crypto';
import {
  chmodSync,
  copyFileSync,
  mkdirSync,
  readFileSync,
  readdirSync,
  rmSync,
  statSync,
} from 'node:fs';
import { join } from 'node:path';

const IMAGE = 'entry.png';
const MAX_BYTES = 1048576; // 1 MiB
const MAX_SIDE = 1024; // pixels

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

// Create the output directory if it is missing, but never delete it: in the
// grader it is a mounted volume, so removing it fails. Empty its children
// instead, then write into it.
mkdirSync(outDir, { recursive: true });
for (const child of readdirSync(outDir)) {
  rmSync(join(outDir, child), { recursive: true, force: true });
}

const source = new URL(`./${IMAGE}`, import.meta.url);

// Refuse to copy anything that is not a PNG: the gate reads the first bytes
// to tell PNG from JPEG, so a misnamed file would be rejected there.
const sourceBytes = readFileSync(source);
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!PNG_MAGIC.every((v, i) => sourceBytes[i] === v)) {
  console.error(`picture: ${IMAGE} is not a PNG (bad signature)`);
  process.exit(1);
}

const target = join(outDir, IMAGE);
copyFileSync(source, target);
chmodSync(target, 0o644);

// Gate limits, checked locally so a bad image is caught before submission:
// at most 1 MiB, at most 1024x1024 pixels (read from the PNG's IHDR chunk).
const bytes = statSync(target).size;
const head = readFileSync(target).subarray(0, 32);
const u32 = (at: number): number =>
  ((head[at]! << 24) | (head[at + 1]! << 16) | (head[at + 2]! << 8) | head[at + 3]!) >>> 0;
const width = u32(16);
const height = u32(20);

const problems: string[] = [];
if (bytes > MAX_BYTES) problems.push(`${IMAGE} is ${bytes} bytes (max ${MAX_BYTES})`);
if (width > MAX_SIDE || height > MAX_SIDE) {
  problems.push(`${IMAGE} is ${width}x${height} pixels (max ${MAX_SIDE}x${MAX_SIDE})`);
}
if (problems.length > 0) {
  for (const p of problems) console.error(`picture cap: ${p}`);
  process.exitCode = 1;
} else {
  // The sha256 lets two runs be compared byte for byte at a glance.
  const sha = createHash('sha256').update(readFileSync(target)).digest('hex');
  console.log(`wrote ${target} (${bytes} bytes, ${width}x${height} pixels, sha256=${sha})`);
}
