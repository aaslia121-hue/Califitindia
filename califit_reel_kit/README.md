# Califit reel kit: install in another Claude

## What's inside
| Path | What it is |
|---|---|
| `CLAUDE.md` | All the rules: never upload without asking, exact exercise names, full reps, pip placement, brand, safe zone, workflow. Claude reads it automatically. |
| `.claude/skills/califit-reels/SKILL.md` | The reel-making skill: tool usage, proven formats, pre-send checklist. |
| `.claude/settings.json` | Permission allow-list. Editing, ffmpeg/python and file sending run without prompts. Uploads and publishing still ask. |
| `tools/` | `creel.py` renderer, frame-sheet tools, cover maker, Drive downloader. |
| `examples/` | The scripts behind every reel and sample made so far (change the paths before reusing). |
| `fonts/` | Anton and Inter Display. |
| `setup.sh` | Installs ffmpeg, faster-whisper, Pillow and the fonts. |

## Install: Claude Code in the cloud (claude.ai/code)
1. Put this folder's contents at the root of a GitHub repo, for example `califit-reels`, and push it. Keep the hidden `.claude` folder.
2. Start sessions with that repo selected. Claude then loads `CLAUDE.md`, the skill and `.claude/settings.json` automatically. The settings file is only read when the session has exactly one repository.
3. Install the tools automatically: in the environment's settings (environment menu → Edit → Setup script), add:
   ```
   if [ -d califit-reels ]; then bash califit-reels/setup.sh; fi
   ```
4. Pick the **Auto** permission mode in the mode dropdown next to the prompt box, if your plan offers it. Cloud sessions already run file edits without asking; Auto also runs most other commands without asking. Bypass permissions isn't offered in the cloud.
5. Reconnect the same connectors in claude.ai settings: Google Drive (to pull client clips) and vidIQ (for research and uploads).

## Install: Claude Code on your own computer
```bash
cd califit_reel_kit && bash setup.sh
```
Then run `claude` inside this folder. To make the rules apply everywhere, copy `CLAUDE.md` to `~/.claude/CLAUDE.md` and the skill folder to `~/.claude/skills/califit-reels/`.

## Install: a Claude.ai Project (chat only, no rendering)
Create a Project and paste `CLAUDE.md` into its instructions. Upload `SKILL.md` and the example scripts as project knowledge. Chat Claude can then plan reels and write captions, but rendering needs Claude Code.

## Keeps asking every time
- Use the **Auto** mode (cloud) or add rules to `.claude/settings.json` → `permissions.allow`.
- Uploads and publishing are deliberately in `ask`. That matches your rule "never upload without asking". Don't move them to `allow`.
