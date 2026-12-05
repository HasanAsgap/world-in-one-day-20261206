// world-in-one-day-20261206: copy the finished front page into the output folder.
//
// The artwork is rendered at build time (see tools/generate.py) and shipped
// in this repo as entry.png. This entrypoint does nothing but copy that
// file to <MAKEFUN_OUTPUT_DIR>/entry.png, so it needs no packages, no
// network, no clock and no randomness. It fails loudly if the copy ends
// up empty, larger than 1 MiB, or not actually a PNG.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1024 * 1024;

// The eight-byte magic that opens every PNG file:
// 89 'P' 'N' 'G' CR LF SUB LF
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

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

// The copied file must actually be a PNG, not a truncated download or a
// wrong file that happens to have the right name. Read its first eight
// bytes and compare them with the PNG signature; anything else means the
// output would not be a viewable image, so stop instead of submitting it.
const head = readFileSync(target).subarray(0, PNG_SIGNATURE.length);
if (!head.equals(PNG_SIGNATURE)) {
  throw new Error(
    `entry.png copy is not a PNG: first bytes are ${head.toString("hex") || "(empty)"}, expected ${PNG_SIGNATURE.toString("hex")}`,
  );
}
