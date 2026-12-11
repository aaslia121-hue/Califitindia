---
name: califit-reels
description: Make Instagram Reels / YouTube Shorts for Califit Coach from client training footage (live online coaching screen recordings). Use when asked to make reels, shorts, samples, client results, challenge videos, covers or captions.
---

# Califit reels

Follow the rules in CLAUDE.md. Never upload without asking.

## Tools (in `tools/`)
- `creel.py`: the renderer. `from creel import *` gives `render(SEG, out_mp4, tmp_dir, extra=[ass_lines])` and `mux_audio(video, out, [(src, src_start, dur, at_time)], total)`.
  - **full** segment: `dict(kind="full", f, st, d, sp, feed=(x,y,w,h), pip=(x,y,w,h), pipw=210, pipxy=(x,y), lab=(x,y,"an7"|"an9"), pre="delogo=...", texts=[...])`
    - `st` is the source start. `d` is the source duration. `sp` is speed (0.4 = slow-mo, 4 = fast-forward).
  - **split** segment: `dict(kind="split", mode="lr"|"tb", d, A=dict(f,st,sp,crop,pre), B=dict(...), texts=[...])`
  - **end** segment: like full but darkened, no pip. It's the CTA card.
  - **texts:** `(style, text, x, y, t0, t1)`.
    - Styles: `Hook` (Anton 250), `Lbl` (Anton 190), `Sub`, `Kick` (yellow caps), `Chip`, `ChipW`.
    - `Y` switches to yellow inline. `\\N` breaks a line.
  - `extra`: raw ASS `Dialogue:` lines for timers, rep counters, coach-cue captions, scrims, etc. `ts(t)` formats a time.
- `strip.py out.jpg clips...`: an 8-frame overview strip per clip.
- `dsheet2.py out.jpg clip "crop=w:h:x:y"|none start end step height`: a fine time-stamped frame sheet.
- `csheet.py out.jpg clips...`: a quick contact sheet.
- `make_covers.py`: 1080×1920 reel covers (grade, rounded cards, Anton headline with one yellow keyword, footer). Edit the paths at the top.
- `dl1.py <drive_file_id> <out>`: chunked Google Drive download through the proxy.

## Proven formats (see `examples/`)
- `s1_handstand_timer.py`: a hold timer at real speed, with the coach's voice and cue captions, ending "COMMENT YOUR TIME".
- `s2_gym_or_home.py`: a split screen, HOME vs GYM, "BOTH WORK".
- `s3_session_walkthrough.py`: the plan view, then each exercise labelled exactly as in the plan.
- `s4_clapping_pushups.py`: a slow-mo hook, then the real set with a rep counter synced to the coach's spoken count.
- `s5_coach_voice_handstand.py`: "WHAT I SAY DURING A HANDSTAND". A cue-caption timer with a labelled 4× section.
- `s6_one_coach_every_setup.py`: a montage, one verified rep per client, tagged HOME/GYM.
- `r4c_gunja.py`, `r5_what_online_coaching_looks_like.py`: client-result and explainer reels.

The examples contain absolute paths from the original machine, so change the paths at the top before running.

## Checklist before sending
- [ ] Exact exercise name, verified
- [ ] At least 1 full rep per clip, no setup footage
- [ ] Pip in a corner, never over the client
- [ ] Text in the safe zone, not over faces, readable (add a dark scrim on light backgrounds)
- [ ] Crop edges clean (no window borders, status bars, cursors or banners)
- [ ] Timers and counters match reality
- [ ] Captions file written
- [ ] Nothing uploaded
