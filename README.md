# लल्लू के लफंगई — Lallu Ke Lafangai 🐐🎬

An original 2D animated comedy series project set in the fictional Bhojpuri village of **हँसपुर (Haspur)** — created for kids/family audiences (4–12). Every day Lallu tries a new "jugaad" and every plan ends in a village-wide laughing riot.

This repo collects the production material for **Episode 01 — "Bhonpu Aur Jalebi Ka Kissa"**:

- **Writing & production docs** — series bible, Episode 01 script, character voice profiles and a lip-sync guide for Bhojpuri dialogue.
- **Character turnarounds** — Lallu, Pinky, Golu, Bhonpu (the goat), Master Jhunjhun and Halwai Chacha, as vector SVG and rendered PNG (flat and painterly variants).
- **Storyboard** — 9-shot Episode 01 storyboard (SVG + PNG).
- **Scene videos** — a short animated scene and a Hindi-dialogue cut of Episode 01 with timed lip-sync, synthesized voices, music and SFX.
- **Generators & render scripts** — Python scripts that draw the character sheets (SVG via Pillow/rsvg) and render the storyboard/animation (espeak-ng, ffmpeg, rsvg-convert).

## Watch & read

| File | What it is |
|---|---|
| `Lallu_Ke_Lafangai_Production_Bible.md` | Series concept, world, cast, episode structure and full Episode 01 shooting script |
| `Bhonpu_Jalebi_Kissa_episode.md` | Scene script for "Bhonpu Aur Jalebi Ka Kissa" with dialogue beats and lip-sync notes |
| `Lallu_Ke_Lafangai_scene.mp4` | Animated scene preview |
| `Lallu_Ke_Lafangai_Hindi.mp4` | Hindi-dialogue Episode 01 cut with voices, music and SFX |
| `Episode01_Storyboard.svg` / `.png` | 9-shot storyboard sheet |
| `*_turnaround.svg` / `.png` | Locked character model sheets: `LALLU`, `PINKY`, `GOLU`, `BHONPU`, `Master_Jhunjhun`, `Halwai_Chacha` |

## Cast

- **Lallu** — energetic young boy, bright and mischievous; the series' master of disastrous jugaad.
- **Pinky** — confident, witty and deadpan.
- **Golu** — innocent, warm and a little slow.
- **Bhonpu** — the comic goat (bleats, mimics humans, never a real animal growl).
- **Master Jhunjhun** — dramatic elderly master who treats small events as grand news.
- **Halwai Chacha** — the warm, calm sweet-shop owner.

## Scripts

| Script | Purpose |
|---|---|
| `lallu_sheet.py`, `lallu_sheet_v2.py` | Lallu turnaround (flat + painterly) |
| `pinky_sheet.py`, `pinky_sheet_v2.py` | Pinky turnaround (flat + painterly) |
| `golu_sheet.py`, `bhonpu_sheet.py`, `support_cast.py`, `upgrade_sheets.py` | Golu, Bhonpu and supporting cast sheets |
| `storyboard.py` | Builds the Episode 01 storyboard SVG/PNG from the locked character vectors |
| `scene_anim.py` | Renders the animated scene frames + audio to MP4 |
| `hindi_video.py` | Renders the Hindi-dialogue version with espeak-ng voices, music and SFX |

Dependencies used during production: Python 3 + Pillow, `rsvg-convert` (librsvg), `ffmpeg`, `espeak-ng`.

> **Note:** the scripts keep the original Termux workspace path as their `BASE` directory (`/data/user/0/ai.antigem/files/home/projects`) and expect sibling assets to sit next to them. Change `BASE` to the folder containing these files (and make sure the `TMP` directory exists / is writable) if you re-run them on another machine.

## Language

The series is written in simple, natural **Bhojpuri** — the everyday spoken variety shared across Bihar, Jharkhand and Eastern Uttar Pradesh — with Hindi dialogue cuts for broader reach.

---

*Original characters, scripts, artwork and animations. All rights reserved by the author.*
