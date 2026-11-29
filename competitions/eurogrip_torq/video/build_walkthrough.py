"""Builds a silent ~118 s slide walkthrough (1920x1080 MP4) that spotlights each section in sync with VIDEO_SCRIPT.md.
Optional: python3 build_walkthrough.py voice.m4a  -> also writes Eurogrip_PitCrew_Video.mp4 with the voice track."""
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
src = Image.open(os.path.join(HERE, "slide.png")).convert("RGB")
SW, SH = src.size; PX = SW / 13.333
base = src.resize((1920, 1080), Image.LANCZOS); k = 1920 / SW
def box(x0, y0, x1, y1): return tuple(int(v * PX * k) for v in (x0, y0, x1, y1))
# (seconds, [spotlight regions in slide inches]) — timings follow VIDEO_SCRIPT.md
segs = [
    (6,  []),                                                        # title / whole slide
    (9,  [(0.3, 2.6, 4.2, 5.3)]),                                    # hook: the gap funnel
    (20, [(4.6, 0.3, 12.98, 1.85)]),                                 # three insights
    (35, [(4.6, 1.9, 12.98, 4.8)]),                                  # Join -> Earn -> Redeem -> Rise
    (25, [(0.3, 5.3, 4.25, 7.4), (4.6, 4.8, 7.9, 6.98), (10.65, 4.8, 12.98, 6.98)]),  # cost, scale, rollout
    (20, [(7.75, 4.8, 10.75, 6.98)]),                                # measurement + close
    (3,  []),
]
os.makedirs(os.path.join(HERE, "frames"), exist_ok=True); paths = []
for i, (dur, regs) in enumerate(segs):
    if regs:
        dim = Image.new("RGBA", base.size, (8, 15, 30, 170)); d = ImageDraw.Draw(dim)
        for r in regs: d.rounded_rectangle(box(*r), radius=18, fill=(0, 0, 0, 0))
        img = Image.alpha_composite(base.convert("RGBA"), dim)
        d2 = ImageDraw.Draw(img)
        for r in regs: d2.rounded_rectangle(box(*r), radius=18, outline=(255, 194, 14, 255), width=5)
        img = img.convert("RGB")
    else:
        img = base
    p = os.path.join(HERE, "frames", f"f{i}.png"); img.save(p); paths.append((p, dur))
# ffmpeg: still images joined with 0.6 s crossfades
F = 0.6; cmd = ["ffmpeg", "-y", "-loglevel", "error"]
for p, d in paths: cmd += ["-loop", "1", "-t", str(d + F), "-i", p]
filt, last, off = [], "[0:v]", 0.0
for i in range(1, len(paths)):
    off += paths[i - 1][1]
    out = f"[v{i}]"; filt.append(f"{last}[{i}:v]xfade=transition=fade:duration={F}:offset={off:.2f}{out}"); last = out
cmd += ["-filter_complex", ";".join(filt), "-map", last, "-r", "30", "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", "20",
        os.path.join(HERE, "walkthrough_silent.mp4")]
subprocess.run(cmd, check=True)
if len(sys.argv) > 1:   # merge the user's voice recording
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(HERE, "walkthrough_silent.mp4"), "-i", sys.argv[1],
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-af", "loudnorm", "-shortest",
                    os.path.join(HERE, "..", "Eurogrip_PitCrew_Video.mp4")], check=True)
print("total seconds:", sum(d for d, _ in segs))
