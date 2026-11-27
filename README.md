# Doppio poster — make a poster, post it on X, win $2

[![make.fun](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![rank](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/firlifirrizqi/doppio-poster-makefun/rank.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![reward](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/firlifirrizqi/doppio-poster-makefun/reward.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)

An entry for the [make.fun bounty "Make a Doppio poster, post it on X, win $2"](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401) ($2 pot, winner-take-all, entries close Monday 30 Nov 2026 00:00 WIB). The post itself is the entry: places go by the post's likes + reposts + quotes after the deadline, highest first.

## The poster

The hook is the relief after the meeting: **"The meeting ends. Your notes are done."** Under it, a live-transcript mock shows the moment that sells Doppio — a speaker switching from Bangla to English mid-sentence and Doppio following along — with chips for Bangla, English and 60+ more languages.

The poster is original, drawn from scratch with PIL (`make_poster.py`, Outfit from Google Fonts): a dark plum card, the official Doppio logo rendered unaltered from the brief's SVG (light variant on the dark background, every `#3B2C56` as `#F3EEE9`), the headline, the transcript card, and a checklist of the brief's facts only — summary + action items right after the meeting, speaker labels and Ask Doppio with timestamped answers, no bot joins your call, audio is never stored — plus the free tier (2 hours a month, no card) and MCP for Claude, ChatGPT & Gemini on Pro and up. Square 1080x1080, big bold text, high contrast, readable at a glance on a phone. No downloaded image, no copied material, no invented features or prices.

![Doppio poster](poster.png)

## The post

The poster is posted on X from the public account [@firrizqi45914](https://x.com/firrizqi45914), with the image attached to the post itself. The exact text is in `POST_TEXT.md`: Firli's own lead-in, then the mandatory caption exactly as written — `AI note taker in 60+ languages. No bot joins. Try free: heydoppio.com/?ref=makefun @heydoppio` — plus one of the account's `makefun-` play codes.

**This entry is NOT submitted yet.** `POST.json` still holds a placeholder URL. The entry is only real once Firli posts the poster on X and the post's real URL is put into `POST.json` — do not submit this repository with the placeholder.

Keep the post up and the account public until the results are out.

## How it works

- `poster.png` — the rendered poster (1080x1080), drawn by `make_poster.py`.
- `make_poster.py` — the PIL script that renders `poster.png` (run it to re-render).
- `POST_TEXT.md` — the exact text for the X post.
- `POST.json` — the X post's URL (placeholder until Firli posts).
- `main.ts` — the entrypoint (Node 22, stdlib only): it copies `POST.json` to `/output/POST.json`, where the gate reads it.

## Run

Re-render the poster:

```sh
python3 make_poster.py
```

Run the entrypoint the way the grader does:

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

`out/POST.json` is then this directory's `POST.json` (once it holds the real post URL).
