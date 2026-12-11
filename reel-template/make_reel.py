#!/usr/bin/env python3
"""Build a 9:16 reel in the style of the reference: a letterboxed 16:9 B-roll band
on black, a two-line serif caption above it, a handle watermark, and a camera-glyph
outro. Timing follows the reference cut for cut (18.8 s, 30 fps).

Usage:
  python3 make_reel.py clip1.mov clip2.mov ... --handle @yourhandle --audio song.m4a -o reel.mp4

A clip can carry a start time: clip3.mov@12.5 uses clip3 from 12.5 s.
With fewer clips than cuts, clips repeat, each time from a later point.
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
A = lambda *p: os.path.join(HERE, "assets", *p)

W, H, FPS = 1080, 1920, 30
BAND_H = 608                      # 16:9 at 1080 wide
BAND_Y = (H - BAND_H) // 2        # centred, as in the reference
# Shot lengths taken from the reference's cuts; the last shot runs under the outro.
SHOTS = [3.37, 2.10, 1.03, 0.73, 1.07, 1.60, 0.87, 1.23, 3.50]
OUTRO_AT = sum(SHOTS)             # 15.5
OUTRO_LEN = 3.3
TOTAL = OUTRO_AT + OUTRO_LEN      # 18.8


def run(cmd):
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if r.returncode:
        sys.exit(f"ffmpeg failed:\n{' '.join(cmd)}\n{r.stderr[-3000:]}")
    return r.stdout


def duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", path])
    return float(json.loads(out)["format"]["duration"])


def esc(text):
    return text.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clips", nargs="+")
    ap.add_argument("--line1", default="Agar mai ek din ke liye tumhara hojau..")
    ap.add_argument("--line2", default="To kya karogi?")
    ap.add_argument("--handle", default="@califitcoach")
    ap.add_argument("--audio", help="music file (or a video to take the sound from)")
    ap.add_argument("--audio-start", type=float, default=0.0)
    ap.add_argument("-o", "--out", default="reel.mp4")
    a = ap.parse_args()

    if not os.path.exists(A("glyph_white.png")):
        run([sys.executable, os.path.join(HERE, "make_glyph.py")])

    clips = []
    for c in a.clips:
        path, _, start = c.partition("@")
        if not os.path.exists(path):
            sys.exit(f"missing clip: {path}")
        clips.append((path, float(start) if start else None, duration(path)))

    tmp = tempfile.mkdtemp(prefix="reel_")
    seg_files, uses = [], {}
    for i, dur in enumerate(SHOTS):
        take = dur + (OUTRO_LEN if i == len(SHOTS) - 1 else 0)
        idx = i % len(clips)
        path, start, length = clips[idx]
        n = uses.get(idx, 0)
        uses[idx] = n + 1
        if start is None or n:
            # spread repeated uses across the clip, skipping the first/last half second
            room = max(0.0, length - take - 1.0)
            start = 0.5 + room * ((0.35 + 0.3 * n) % 1.0)
        start = max(0.0, min(start, max(0.0, length - take)))
        seg = os.path.join(tmp, f"s{i:02d}.mp4")
        vf = (f"scale={W}:{BAND_H}:force_original_aspect_ratio=increase,crop={W}:{BAND_H},"
              f"fps={FPS},setsar=1,eq=saturation=0.82:contrast=1.06:brightness=-0.035:gamma=0.95,vignette=PI/5,format=yuv420p,tpad=stop_mode=clone:stop_duration={take}")
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{start:.3f}", "-i", path, "-t", f"{take:.3f}",
             "-vf", vf, "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "14", seg])
        seg_files.append(seg)

    lst = os.path.join(tmp, "list.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{s}'\n" for s in seg_files)
    band = os.path.join(tmp, "band.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
         "-t", f"{TOTAL}", "-c", "copy", band])

    serif, bebas = A("LibreBaskerville.ttf"), A("BebasNeue-Regular.ttf")
    k = f"clip((T-{OUTRO_AT})/0.6,0,1)"                  # outro ramp for blend (T)
    kt = f"clip((t-{OUTRO_AT})/0.6,0,1)"                 # same ramp for drawtext (t)
    cap = (f"fontfile='{serif}':fontsize=44:fontcolor=white:borderw=1:bordercolor=white@0.6:"
           f"x=(w-text_w)/2:alpha='1-0.7*{kt}'")
    small_alpha = f"1-clip((t-{OUTRO_AT - 0.3})/0.3,0,1)"
    fc = [
        f"color=c=black:s={W}x{H}:r={FPS}:d={TOTAL}[bg]",
        f"[0:v]split[v0][v1];[v1]lutyuv=y=16:u=128:v=128[blk];"
        f"[v0][blk]blend=all_expr='A+(B-A)*0.85*{k}'[band]",
        f"[bg][band]overlay=0:{BAND_Y}[b1]",
        f"[b1]drawtext=text='{esc(a.line1)}':y={BAND_Y - 160}:{cap},"
        f"drawtext=text='{esc(a.line2)}':y={BAND_Y - 104}:{cap},"
        f"drawtext=text='{esc(a.handle)}':fontfile='{bebas}':fontsize=30:fontcolor=white:"
        f"x=58:y={BAND_Y + BAND_H - 58}:alpha='{small_alpha}',"
        f"drawtext=text='{esc(a.handle)}':fontfile='{bebas}':fontsize=60:fontcolor=white:"
        f"x=(w-text_w)/2:y=1072:alpha='clip((t-{OUTRO_AT + 0.25})/0.4,0,1)'[b2]",
        f"[1:v]scale=34:34,format=rgba,fade=t=out:st={OUTRO_AT - 0.3}:d=0.3:alpha=1[gs]",
        f"[2:v]scale=156:156,format=rgba,fade=t=in:st={OUTRO_AT + 0.1}:d=0.4:alpha=1[gb]",
        f"[b2][gs]overlay=58:{BAND_Y + BAND_H - 100}:shortest=1[b3]",
        f"[b3][gb]overlay=(W-w)/2:840:shortest=1,format=yuv420p[vout]",
    ]
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", band,
           "-loop", "1", "-framerate", str(FPS), "-t", f"{TOTAL}", "-i", A("glyph_white.png"),
           "-loop", "1", "-framerate", str(FPS), "-t", f"{TOTAL}", "-i", A("glyph_gradient.png")]
    if a.audio:
        cmd += ["-ss", f"{a.audio_start}", "-i", a.audio]
        fc.append(f"[3:a]atrim=0:{TOTAL},afade=t=out:st={TOTAL - 1.2}:d=1.2,asetpts=PTS-STARTPTS[aout]")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]"]
    if a.audio:
        cmd += ["-map", "[aout]", "-c:a", "aac", "-b:a", "192k"]
    cmd += ["-t", f"{TOTAL}", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", a.out]
    run(cmd)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
