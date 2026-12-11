"""Client-result reel renderer (Califit brand). Silent 1080x1920, burned ASS text.
Segment kinds:
  full : dict(kind='full', f, st, d, sp, feed=(x,y,w,h), pip=(x,y,w,h)|None, pre='', pipw=300, texts=[...])
  end  : same as full, darkened, no pip
  split: dict(kind='split', d, mode='lr'|'tb', A=dict(f,st,sp,crop,pre), B=dict(...), texts=[...])
texts: (style, text, x, y, t0, t1)   style in Hook/Lbl/Sub/Kick/Chip
"""
import subprocess, os, re
from PIL import ImageFont
Y = "{\\c&H00D4FF&}"
FPS = 30
FA = ImageFont.truetype(os.path.expanduser("~/.fonts/Anton-Regular.ttf"), 100)
HDR = """[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hook,Anton,250,&H00FFFFFF,&H00FFFFFF,&H50000000,&H78000000,0,0,0,0,100,100,1,0,1,6,4,5,50,50,0,1
Style: Lbl,Anton,190,&H00FFFFFF,&H00FFFFFF,&H50000000,&H78000000,0,0,0,0,100,100,1,0,1,5,3,5,50,50,0,1
Style: Sub,Inter Display SemiBold,60,&H00FFFFFF,&H00FFFFFF,&H50000000,&H78000000,0,0,0,0,100,100,0,0,1,4,2,5,50,50,0,1
Style: Kick,Inter Display ExtraBold,48,&H0000D4FF,&H0000D4FF,&H50000000,&H78000000,0,0,0,0,100,100,6,0,1,4,2,5,50,50,0,1
Style: Lab,Inter Display ExtraBold,34,&H00FFFFFF,&H00FFFFFF,&H50000000,&H78000000,0,0,0,0,100,100,3,0,1,3,1,7,50,50,0,1
Style: Chip,Anton,150,&H000B0B0B,&H000B0B0B,&H0000D4FF,&H0000D4FF,0,0,0,0,100,100,2,0,3,14,0,7,50,50,0,1
Style: ChipW,Anton,150,&H00FFFFFF,&H00FFFFFF,&H000B0B0B,&H000B0B0B,0,0,0,0,100,100,2,0,3,14,0,7,50,50,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
SIZE = {"Hook": 250, "Lbl": 190, "Sub": 60, "Kick": 48, "Chip": 150, "ChipW": 150}


def ts(t):
    return f"{int(t//3600)}:{int(t % 3600//60):02d}:{t % 60:05.2f}"


def fitw(txt, sty, size):
    p = re.sub(r"\{[^}]*\}", "", txt)
    if sty in ("Hook", "Lbl", "Chip", "ChipW"):
        return FA.getlength(p) * size / 100 * 0.63
    return len(p) * size * (0.85 if sty == "Kick" else 0.62)


def enc(fc, inputs, d, out):
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for f, st, dur in inputs:
        cmd += ["-ss", f"{st:.2f}", "-t", f"{dur:.2f}", "-i", f]
    cmd += ["-filter_complex", fc, "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "veryfast",
            "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), "-t", f"{d:.3f}", out]
    subprocess.run(cmd, check=True)


def crop(c):
    x, y, w, h = c
    return f"crop={w}:{h}:{x}:{y}"


def piece_full(i, s, tmp, end=False):
    pre = (s.get("pre") + ",") if s.get("pre") else ""
    sp = s["sp"]; do = s["d"] / sp; out = f"{tmp}p{i}.mp4"
    fc_ = crop(s["feed"])
    dark = ",eq=brightness=-0.28:saturation=0.7,boxblur=6:1" if end else ""
    bg = (f"[b]{fc_},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
          f"boxblur=30:3,eq=brightness=-0.3:saturation=0.8[bg];")
    fg = f"[a]{fc_},scale=1080:1330:force_original_aspect_ratio=decrease,setsar=1{dark}[fg];"
    tail = f",setpts=PTS/{sp},fps={FPS},eq=contrast=1.05:saturation=1.08[v]"
    pip = s.get("pip")
    info = {}
    if pip and not end:
        pw = s.get("pipw", 300); piph = int(pip[3] * pw / pip[2]) // 2 * 2
        fc = (f"[0:v]{pre}split=3[a][b][c];" + fg + bg +
              f"[c]{crop(pip)},scale={pw}:{piph},pad={pw+12}:{piph+12}:6:6:color=0xFFD400[pip];"
              f"[bg][fg]overlay=(W-w)/2:575+(1330-h)/2[v1];[v1][pip]overlay={s.get('pipxy',(48,1440-piph-12))[0]}:{s.get('pipxy',(48,1440-piph-12))[1]}" + tail)
        info["lab"] = s.get("lab", (54, 1440 - piph - 12 - 44))
    else:
        fc = f"[0:v]{pre}split=2[a][b];" + fg + bg + "[bg][fg]overlay=(W-w)/2:575+(1330-h)/2" + tail
    enc(fc, [(s["f"], s["st"], s["d"] + 0.3)], do, out)
    return out, do, info


def piece_split(i, s, tmp):
    d = s["d"]; out = f"{tmp}p{i}.mp4"
    if s["mode"] == "lr":
        W, H = s.get("pw", 510), s.get("ph", 912); gap = s.get("gap", 12)
        x0 = (1080 - 2 * (W + 12) - gap) // 2; y0 = s.get("y0", 486)
        pa = (x0, y0); pb = (x0 + W + 12 + gap, y0)
    else:
        W, H = s.get("pw", 1040), s.get("ph", 540); gap = s.get("gap", 12)
        x0 = (1080 - W - 12) // 2; y0 = s.get("y0", 420)
        pa = (x0, y0); pb = (x0, y0 + H + 12 + gap)
    A, B = s["A"], s["B"]
    def ch(k, S, lbl):
        pre = (S.get("pre") + ",") if S.get("pre") else ""
        return (f"[{k}]{pre}{crop(S['crop'])},scale={W}:{H}:force_original_aspect_ratio=increase,"
                f"crop={W}:{H},setsar=1,setpts=(PTS-STARTPTS)/{S['sp']},fps={FPS},"
                f"pad={W+12}:{H+12}:6:6:color=0xFFD400{lbl}")
    preB = (B.get("pre") + ",") if B.get("pre") else ""
    fc = (ch("0:v", A, "[pa]") + ";" + "[1:v]split=2[b1][b2];" + ch("b1", B, "[pb]") + ";" +
          f"[b2]{preB}{crop(B['crop'])},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
          f"boxblur=34:3,eq=brightness=-0.38:saturation=0.7,setpts=(PTS-STARTPTS)/{B['sp']},fps={FPS}[bg];"
          f"[bg][pa]overlay={pa[0]}:{pa[1]}[v1];[v1][pb]overlay={pb[0]}:{pb[1]},eq=contrast=1.05:saturation=1.08[v]")
    enc(fc, [(A["f"], A["st"], d * A["sp"] + 0.3), (B["f"], B["st"], d * B["sp"] + 0.3)], d, out)
    return out, d, {"pa": pa, "pb": pb, "W": W, "H": H}


def text_events(texts, T, do):
    ev = []
    for sty, txt, x, y, t0, t1 in texts:
        size = SIZE[sty]; lines = txt.split("\\N"); n = len(lines)
        pitch = (0.5 if sty in ("Hook", "Lbl") else 0.62) * size
        a = T + (t0 or 0); b = T + (t1 if t1 is not None else do)
        for k, ln in enumerate(lines):
            ly = int(y + (k - (n - 1) / 2) * pitch)
            if sty in ("Chip", "ChipW"):
                # x,y = top-left; size param via \fs
                fs = x[1] if isinstance(x, tuple) else 64
                xx = x[0] if isinstance(x, tuple) else x
                ev.append(f"Dialogue: 4,{ts(a)},{ts(b)},{sty},,0,0,0,,{{\\an7\\pos({xx},{ly})\\fs{fs}\\fad(120,80)}}{ln}")
                continue
            maxw = 940
            fct = min(1, maxw / max(1, fitw(ln, sty, size)))
            fs = f"\\fscx{int(fct*100)}\\fscy{int(fct*100)}" if fct < 0.995 else ""
            mv = (f"\\move({x},{ly+26},{x},{ly},0,220)" if sty in ("Hook", "Lbl")
                  else f"\\move({x},{ly+16},{x},{ly},40,260)")
            ev.append(f"Dialogue: 2,{ts(a)},{ts(b)},{sty},,0,0,0,,{{\\an5{mv}\\fad(140,90)\\blur4{fs}}}{ln}")
    return ev


def render(SEG, out, tmp, extra=None, extra_hdr=""):
    os.makedirs(tmp, exist_ok=True); os.makedirs(os.path.dirname(out), exist_ok=True)
    pieces = []; ev = []; T = 0
    for i, s in enumerate(SEG):
        k = s["kind"]
        if k == "split":
            p, do, info = piece_split(i, s, tmp)
        else:
            p, do, info = piece_full(i, s, tmp, end=(k == "end"))
            if "lab" in info:
                lab = info["lab"]; lx, ly = lab[0], lab[1]; an = f"\\{lab[2]}" if len(lab) > 2 else ""
                ev.append(f"Dialogue: 3,{ts(T)},{ts(T+do)},Lab,,0,0,0,,{{{an}\\pos({lx},{ly})}}LIVE ONLINE SESSION")
        pieces.append(p)
        ev += text_events(s.get("texts", []), T, do)
        T += do
    ev += (extra or [])
    open(tmp + "t.ass", "w").write(HDR + extra_hdr + "\n".join(ev) + "\n")
    open(tmp + "list.txt", "w").write("".join(f"file '{p}'\n" for p in pieces))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", tmp + "list.txt", "-c", "copy", tmp + "j.mp4"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp + "j.mp4", "-f", "lavfi", "-t", f"{T:.2f}", "-i", "anullsrc=r=48000:cl=stereo",
                    "-filter_complex", f"[0:v]ass={tmp}t.ass[v]", "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-preset", "medium",
                    "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-t", f"{T:.2f}", out], check=True)
    print("OK", out, round(T, 1))
    return T


def mux_audio(video, out, clips, total, gain_db=0):
    """clips: list of (file, src_start, dur, at) -> source audio placed at `at` seconds; rest silent. Loudness-normalised."""
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", video]
    parts = []
    for k, (f, st, d, at) in enumerate(clips):
        cmd += ["-ss", f"{st:.2f}", "-t", f"{d:.2f}", "-i", f]
        ms = int(at * 1000)
        parts.append(f"[{k+1}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.08,afade=t=out:st={d-0.15:.2f}:d=0.15,adelay={ms}|{ms}[a{k}]")
    mix = "".join(f"[a{k}]" for k in range(len(clips)))
    fc = ";".join(parts) + f";{mix}amix=inputs={len(clips)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,apad,atrim=0:{total:.2f}[a]"
    cmd += ["-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
            "-ar", "48000", "-movflags", "+faststart", "-t", f"{total:.2f}", out]
    subprocess.run(cmd, check=True)
    print("AUDIO OK", out)
