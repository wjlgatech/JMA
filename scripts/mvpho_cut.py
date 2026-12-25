#!/usr/bin/env python3
"""MVPHO review cut v0: real JMA footage (2026-12-16) + TO-FILM cards + temp VO + original music bed.
Usage: python3 -I mvpho_cut.py <lang en|zh>"""
import json, os, subprocess, sys

LANG = sys.argv[1] if len(sys.argv) > 1 else "en"
ROOT = os.path.expanduser("~/Movies/JMA-2026-12-16-movement-mv")
OUT = f"{ROOT}/mvpho"
TMP = f"{OUT}/tmp-{LANG}"
os.makedirs(TMP, exist_ok=True)
FONT = "/System/Library/Fonts/Hiragino Sans GB.ttc"
SRC = lambda n: f"{ROOT}/shorts/src/jma101-short-{n}.mp4"

# Each segment: clip (file, start, dur, speed) or card; caption lines (en, zh); temp VO (en, zh).
SEG = [
 dict(card=["MVPHO", "one body . four letters", "一个身体 . 四个字母", "M momentum  P precision", "H hardness  O oscillation"],
      vo=("M V P H O. One body, four letters.", "M V P H O。一个身体，四个字母。")),
 dict(clip=("4-chain", 0, 13, 1), cap=("M . MOMENTUM", "hip > shoulder > fist, like a whip", "胯 > 肩 > 拳，像甩鞭子"),
      vo=("M is momentum. It starts at the hip, then the shoulder, then the fist. Like a whip.",
          "M 是动量。先转胯，再送肩，拳最后到，像甩鞭子。")),
 dict(clip=("4-chain", 4, 3.2, 0.4), cap=("M . SLOW", "the back pocket turns first", "看后裤兜：它先转"),
      vo=("Watch the back pocket. It turns before the glove moves.", "看后裤兜。手套还没动，它先转。")),
 dict(clip=("6-ground", 16, 11, 1), cap=("M . LEVEL 2", "knees carry what the floor sends", "膝盖只传递地面给的力"),
      vo=("Level two. Knees and elbows only carry what the floor sends.", "第二层。膝和肘，只传递地面送上来的力。")),
 dict(card=["P . PRECISION", "TO FILM . EPISODE 2", "10 inches vs 10 feet", "20 short strikes vs 20 jabs", "at one sticky-note dot", "count every hit on screen", "10 英寸 vs 10 英尺 . 数命中"],
      vo=("P is precision. Ten inches beats ten feet. We film that next, and count every hit.",
          "P 是精准。十英寸胜过十英尺。下一集就拍这个，每一下都数。")),
 dict(clip=("2-centre", 0, 10, 1), cap=("H . HARDNESS", "hard is a shape, not a callus", "硬，是结构，不是老茧"),
      vo=("H is hardness. Hard is a shape, not a callus. A stacked body does not fold.",
          "H 是硬度。硬是一种结构，不是老茧。骨架对齐，身体就不会折。")),
 dict(card=["H . TO FILM . EPISODE 3", "bent wrist vs aligned wrist", "10 slow pushes each", "", "NEVER STRIKE YOUR HEAD", "永远不要用头去撞"],
      vo=("And never strike your head. The skull can adapt. The brain behind it cannot.",
          "还有，永远不要用头去撞。头骨能适应，后面的大脑不能。")),
 dict(clip=("1-timing", 0, 12, 1), cap=("O . OSCILLATION", "loose joints . one hand guides, one hand answers", "关节松活 . 一手引，一手打"),
      vo=("O is oscillation. Loose joints, head to knee. From Wing Chun: one hand guides, the other answers.", "O 是摆荡。从头到膝，关节松活。咏春讲：一只手引路，一只手出击。")),
 dict(clip=("5-yield", 0, 12, 1), cap=("O . ONE FOOT HOLDS", "one foot holds, one foot steers", "一脚实，一脚虚"),
      vo=("From Tai Chi: one foot holds you up, the other steers. Rarely both. That is how you turn his push into your next move.", "太极讲虚实：一只脚撑住，另一只脚引方向，很少两只脚同时吃重。这样，他的推力就变成你的下一招。")),
 dict(card=["max impact & calling", "=", "min cost & weariness", "", "影响与呼召最大化", "代价与疲惫最小化", "", "Joyful Martial Arts . 歡樂武道"],
      vo=("To maximise impact and calling, minimise cost and weariness. Joyful Martial Arts.",
          "要让影响和呼召最大，就让代价和疲惫最小。歡樂武道。")),
]

def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)

def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)

def esc(s):
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "").replace("%", "\\%").replace(",", "\\,")

def dt(text, y, size, color="white", box=True):
    b = ":box=1:boxcolor=black@0.55:boxborderw=18" if box else ""
    return f"drawtext=fontfile='{FONT}':text='{esc(text)}':fontsize={size}:fontcolor={color}:x=(w-text_w)/2:y={y}{b}"

voice = "Samantha" if LANG == "en" else "Tingting"
parts, t = [], 0.0
vo_inputs = []
for i, s in enumerate(SEG):
    vo = f"{TMP}/vo{i}.aiff"
    run(["say", "-v", voice, "-r", "175", "-o", vo, s["vo"][0 if LANG == "en" else 1]])
    vd = dur(vo)
    seg = f"{TMP}/seg{i}.mp4"
    if "card" in s:
        d = max(4.0, vd + 1.0)
        lines = s["card"]
        f = [dt(lines[0], 560, 96, "#d97757", box=False)]
        for k, ln in enumerate(lines[1:]):
            if ln:
                f.append(dt(ln, 720 + k * 95, 56, "white", box=False))
        run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c=#141413:s=1080x1920:r=30:d={d}",
             "-vf", ",".join(f), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-an", seg])
    else:
        n, st, ln, sp = s["clip"]
        out_len = ln / sp
        d = max(out_len, vd + 0.6)
        title, en, zh = s["cap"]
        f = [f"setpts={1/sp}*PTS", f"tpad=stop_mode=clone:stop_duration={max(0, d - out_len):.2f}",
             dt(title, 150, 64, "#d97757"), dt(en, 1560, 50), dt(zh, 1660, 50)]
        run(["ffmpeg", "-y", "-ss", str(st), "-t", str(ln), "-i", SRC(n), "-vf", ",".join(f), "-r", "30",
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-an", "-t", f"{d:.2f}", seg])
    d = dur(seg)
    vo_inputs.append((vo, t + 0.3))
    parts.append(seg)
    t += d

lst = f"{TMP}/list.txt"
open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
video = f"{TMP}/video.mp4"
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video])
total = dur(video)

# Original music bed (synthesised here, so no licence question): 90 BPM low pulse + soft fifth drone.
music = f"{TMP}/music.wav"
beat = 60 / 90
expr = (f"0.55*sin(2*PI*55*t)*exp(-9*mod(t\\,{beat:.4f}))"
        f"+0.05*sin(2*PI*110*t)+0.035*sin(2*PI*165*t)")
run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"aevalsrc={expr}:s=44100:d={total:.2f}",
     "-af", f"afade=t=in:d=2,afade=t=out:st={total-3:.2f}:d=3,volume=0.5", music])

cmd = ["ffmpeg", "-y", "-i", video, "-i", music]
for v, _ in vo_inputs:
    cmd += ["-i", v]
fl = []
for k, (_, at) in enumerate(vo_inputs):
    ms = int(at * 1000)
    fl.append(f"[{k+2}:a]aresample=44100,adelay={ms}|{ms},volume=1.6[v{k}]")
mix = "".join(f"[v{k}]" for k in range(len(vo_inputs)))
fl.append(f"[1:a]volume=0.35[m];{mix}amix=inputs={len(vo_inputs)}:normalize=0[vo];[m][vo]amix=inputs=2:normalize=0[a]")
final = f"{OUT}/mvpho-review-cut-v0.{LANG}.mp4"
cmd += ["-filter_complex", ";".join(fl), "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "26",
        "-preset", "medium", "-c:a", "aac", "-b:a", "128k", "-shortest", final]
run(cmd)
print(json.dumps({"file": final, "seconds": round(dur(final), 1), "MB": round(os.path.getsize(final) / 1e6, 1)}))
