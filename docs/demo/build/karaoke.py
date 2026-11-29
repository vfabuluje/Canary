"""Word-by-word captions (2-3 words at a time, spoken word in Canary yellow).
  karaoke.py overlay -> canary-demo-captions-overlay.mp4 (bold outlined text over the video)
  karaoke.py strip   -> canary-demo-subtitled.mp4 (navy strip under the video, 1920x1230; the chosen style)
ffmpeg here lacks libass, so caption frames are drawn with Pillow and piped in as raw RGBA video."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

MODE = sys.argv[1] if len(sys.argv) > 1 else "overlay"
D = os.path.expanduser("~/code/canary/docs/demo"); S = os.path.dirname(os.path.abspath(__file__)); B = S + "/build"
VOICES = ["Hook", "What canary is", "The result and the honest miss", "Why it missed", "The ai agents", "Close"]
OFF, FPS, W = 0.2, 30, 1920
YELLOW, WHITE, NAVY = (255, 214, 10, 255), (255, 255, 255, 255), (20, 22, 40, 255)
FONT = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 70, index=1)  # Helvetica Neue Bold
BAND = 150 if MODE == "strip" else 200

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)

# ---- word timings on the final timeline (same fixes as build.py's .srt)
fix = {"rings": "ranks", "bill": "built", "SVP's": "SVB's", "S-V-B": "SVB", "S-V-B.": "SVB.", "DBT,": "dbt,", "DBT": "dbt", "check": "checked"}
words = json.load(open(S + "/words.json")); allw = []; t0 = 0.0
for i, v in enumerate(VOICES):
    glued = []
    for w, a, b in words[v + ".m4a"]:
        w = w.strip(); a += t0 + OFF; b += t0 + OFF
        if glued and w[:1] in "-." and w != "-": glued[-1] = [glued[-1][0] + w, glued[-1][1], b]
        else: glued.append([w, a, b])
    for n, g in enumerate(glued):
        g[0] = fix.get(g[0], g[0])
        nxt = glued[n + 1][0] if n + 1 < len(glued) else ""; prv = glued[n - 1][0] if n else ""
        if g[0] == "its" and prv == "Behind": g[0] = "it's a"
        if g[0] == "March," and nxt.startswith("2023"): g[0] = "March"
        if g[0] == "day" and nxt == "faster": g[0] = "day,"
        if g[0] == "me," and prv == "for": g[0] = "me:"
    allw += glued; t0 += dur(f"{B}/s{i + 1}.mp4")
total = dur(D + "/canary-demo.mp4")

# ---- 2-3 word chunks: break after punctuation, at 3 words, or when the line gets long
chunks, cur = [], []
for w in allw:
    if cur and (w[1] - cur[-1][2] > 0.6 or len(" ".join(x[0] for x in cur + [w])) > 22): chunks.append(cur); cur = []
    cur.append(w)
    if len(cur) == 3 or w[0][-1] in ".,?!:": chunks.append(cur); cur = []
if cur: chunks.append(cur)

def render(chunk, hi):
    img = Image.new("RGBA", (W, BAND), NAVY if MODE == "strip" else (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    txt = " ".join(x[0] for x in chunk); asc, de = FONT.getmetrics()
    x = (W - d.textlength(txt, font=FONT)) / 2; y = (BAND - asc - de) / 2
    for k, w in enumerate(chunk):
        kw = dict(stroke_width=6, stroke_fill=(0, 0, 0, 255)) if MODE == "overlay" else {}
        d.text((x, y), w[0], font=FONT, fill=YELLOW if k == hi else WHITE, **kw)
        x += d.textlength(w[0] + " ", font=FONT)
    return img.tobytes()

blank = Image.new("RGBA", (W, BAND), NAVY if MODE == "strip" else (0, 0, 0, 0)).tobytes(); cache = {}
def frame_at(t):
    for ci, c in enumerate(chunks):
        end = c[-1][2] + 0.3
        if ci + 1 < len(chunks): end = min(end, chunks[ci + 1][0][1])
        if c[0][1] <= t < end:
            hi = max(k for k, w in enumerate(c) if w[1] <= t)
            if (ci, hi) not in cache: cache[(ci, hi)] = render(c, hi)
            return cache[(ci, hi)]
    return blank

out = f"{D}/canary-demo-subtitled.mp4" if MODE == "strip" else f"{D}/canary-demo-captions-{MODE}.mp4"
if MODE == "strip": fc = "[0:v][1:v]vstack=inputs=2,format=yuv420p[v]"
else: fc = f"[0:v][1:v]overlay=x=0:y=H-h-30:format=auto,format=yuv420p[v]"
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-i", D + "/canary-demo.mp4",
                      "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{BAND}", "-r", str(FPS), "-i", "-",
                      "-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "medium",
                      "-crf", "18", "-c:a", "copy", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for f in range(int(total * FPS) + 1): p.stdin.write(frame_at(f / FPS))
p.stdin.close(); p.wait()
print(MODE, len(chunks), "chunks ->", out)
