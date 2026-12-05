// world-in-one-day-20261206: copy the finished front page into the output folder.
//
// The artwork is rendered at build time (see tools/generate.py) and shipped
// in this repo as entry.png. This entrypoint does nothing but copy that
// file to <MAKEFUN_OUTPUT_DIR>/entry.png, so it needs no packages, no
// network, no clock and no randomness. It fails loudly if the copy ends
// up empty or larger than 1 MiB.

import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1024 * 1024;

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });

const target = join(outDir, "entry.png");
copyFileSync(source, target);

const size = statSync(target).size;
if (size === 0) {
  throw new Error("entry.png copy is empty");
}
if (size > MAX_BYTES) {
  throw new Error(`entry.png copy is ${size} bytes, over the 1 MiB limit`);
}
