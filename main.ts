// THE WORLD TODAY — front page for Friday 4 December 2026.
// Entry for make.fun bounty news-image-20261204:
// "Sum up 4 December's world news in one image".
//
// main.ts (Node 22, standard library only) drives the drawing:
// it runs the bundled Python/PIL renderer (draw.py, same folder)
// and checks the finished page before reporting success.
//
// Usage:
//   MAKEFUN_OUTPUT_DIR=/output node main.ts
// Without MAKEFUN_OUTPUT_DIR the page goes to /output/entry.png,
// the path the bounty expects. A relative ./out fallback is used
// only when /output cannot be created (local runs without root).

import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import * as fs from "node:fs";
import * as path from "node:path";

const REPO_ROOT = path.dirname(new URL(import.meta.url).pathname);
const DRAW_SCRIPT = path.join(REPO_ROOT, "draw.py");

function outputDir(): string {
  const fromEnv = process.env.MAKEFUN_OUTPUT_DIR;
  if (fromEnv && fromEnv.trim().length > 0) return fromEnv;
  return "/output";
}

function main(): void {
  const outDir = outputDir();
  fs.mkdirSync(outDir, { recursive: true });
  const outPath = path.join(outDir, "entry.png");

  if (!fs.existsSync(DRAW_SCRIPT)) {
    throw new Error(`renderer missing: ${DRAW_SCRIPT}`);
  }

  // draw.py renders the whole page deterministically: no network,
  // no clock, no randomness — the same bytes every run.
  execFileSync("python3", [DRAW_SCRIPT, outPath], {
    cwd: REPO_ROOT,
    stdio: "inherit",
    env: { ...process.env, PYTHONHASHSEED: "0" },
  });

  const stat = fs.statSync(outPath);
  if (stat.size > 1024 * 1024) {
    throw new Error(`entry.png is ${stat.size} bytes, over the 1 MiB limit`);
  }

  // Minimal PNG check: signature + IHDR width/height must be 1024x1024.
  const head = fs.readFileSync(outPath);
  const pngSig = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (!head.subarray(0, 8).equals(pngSig) || head.toString("ascii", 12, 16) !== "IHDR") {
    throw new Error("entry.png is not a valid PNG");
  }
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (width !== 1024 || height !== 1024) {
    throw new Error(`entry.png is ${width}x${height}, expected 1024x1024`);
  }

  // Outputs are collected by another user: leave the file world-readable.
  fs.chmodSync(outPath, 0o644);
  const mode = fs.statSync(outPath).mode & 0o777;
  if (mode !== 0o644) {
    throw new Error(`entry.png has mode ${mode.toString(8)}, expected 644`);
  }

  const sha256 = createHash("sha256").update(fs.readFileSync(outPath)).digest("hex");
  console.log(`wrote ${outPath} (${stat.size} bytes, 1024x1024, sha256 ${sha256})`);
}

main();
