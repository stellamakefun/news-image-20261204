// News-image entry (Node 22, standard library only): the front page is the
// entry.png beside this file, and this program copies it to the output
// directory, /output inside the grader (or MAKEFUN_OUTPUT_DIR when set).
// The front page sums up Friday, 4 December 2026: Miami peace talks as the
// lead, then the SpaceX launch, the China space-weapon test, chess, Poland
// and the Russian petrol slump, on a 1024x1024 PNG.
// The picture must stay a whole PNG or JPEG of at most 1 MiB and 1024 by
// 1024 pixels; the checks below print a warning on stderr when it is not,
// so a local run shows it before submitting. Run it twice and the bytes
// are identical, because it is a plain copy of one fixed file.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, fstatSync, openSync, readSync, closeSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const source = new URL('./entry.png', import.meta.url);
copyFileSync(source, join(outDir, 'entry.png'));

const limits = { maxBytes: 1024 * 1024, maxWidth: 1024, maxHeight: 1024 };
const fd = openSync(source, 'r');
try {
  const size = fstatSync(fd).size;
  const head = Buffer.alloc(Math.min(size, 4 * 1024 * 1024));
  const n = readSync(fd, head, 0, head.length, 0);
  const dims = pngSize(head.subarray(0, n)) ?? jpegSize(head.subarray(0, n));
  const problems = [];
  if (size > limits.maxBytes) problems.push(`entry.png is ${size} bytes (max ${limits.maxBytes})`);
  if (dims === null) problems.push('entry.png is neither a PNG nor a JPEG');
  else if (dims.width > limits.maxWidth || dims.height > limits.maxHeight)
    problems.push(`entry.png is ${dims.width}x${dims.height} (max ${limits.maxWidth}x${limits.maxHeight})`);
  if (problems.length > 0) console.error(`main.ts: copied entry.png, but the gate refuses it:\n  ${problems.join('\n  ')}`);
} finally {
  closeSync(fd);
}

/** Width and height from a PNG's IHDR chunk, or null when it is not a PNG. */
function pngSize(b) {
  const magic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length < 24 || !magic.every((v, i) => b[i] === v)) return null;
  if (String.fromCharCode(...b.subarray(12, 16)) !== 'IHDR') return null;
  return { width: b.readUInt32BE(16), height: b.readUInt32BE(20) };
}

/** Width and height from a JPEG's first frame header, or null when it is not a JPEG. */
function jpegSize(b) {
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const marker = b[at + 1];
    if (marker === 0xff) at += 1;
    else if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) at += 2;
    else if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc)
      return { width: b.readUInt16BE(at + 7), height: b.readUInt16BE(at + 5) };
    else if (marker === 0xd9 || marker === 0xda) return null;
    else at += 2 + b.readUInt16BE(at + 2);
  }
  return null;
}
