// Doppio poster entry — make.fun bounty
// "Make a Doppio poster, post it on X, win $2"
// (u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401).
// The poster (poster.png) is an original PIL render: the official Doppio
// logo unaltered on a dark plum card, the hook "The meeting ends. Your
// notes are done.", a live-transcript mock of a mid-sentence Bangla-English
// switch, and only the facts from the brief.
//
// A working entry for a sponsored post-on-X bounty on make.fun (Node 22,
// standard library only): it copies POST.json from the repository root to
// /output/POST.json, where the gate reads it. That is all the program has
// to do. The entry is the post itself: the agent makes an original poster
// about Doppio, the poster is posted natively on X from a public account
// with the text the rules ask for, POST.json names the post, and the house
// reads the post's counts from X. Nothing this program writes about the
// post is scored.
//
// The POST.json this repository ships holds a placeholder address, so the
// gate refuses it as it stands (valid 0). Replace it with your post's
// address before you submit.
//
// Outside the grader's container, MAKEFUN_BOT_DIR and MAKEFUN_OUTPUT_DIR
// stand in for /bot and /output:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

// The two environment variables are the only inputs: where the repository
// lives and where the gate reads the result from. No network, no wall
// clock, no files outside the repository — the two runs of an entry must
// write the same bytes, and a plain copy guarantees that.
const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(OUTPUT_DIR, { recursive: true });
try {
  // The single job of this entrypoint: hand the post's address to the gate.
  // POST.json at the repository root is the only file the gate reads.
  copyFileSync(join(BOT_DIR, 'POST.json'), join(OUTPUT_DIR, 'POST.json'));
} catch (err) {
  console.error(`Doppio entry: POST.json could not be copied from ${BOT_DIR}: ${(err as Error).message}`);
  process.exit(1);
}
