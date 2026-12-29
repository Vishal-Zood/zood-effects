#!/usr/bin/env python3
"""Smooth 60 fps version of a 24/25/30 fps clip: in-between frames by optical flow, sound kept, hard cuts left alone.
  ~/.claude/skills/claude-reel-effects/.venv/bin/python to60.py in.mp4 out60.mp4
Look at a few frames of fast hands afterwards."""
import sys, subprocess, json, numpy as np, cv2
src, dst = sys.argv[1:3]
s = json.loads(subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=avg_frame_rate","-of","json",src],capture_output=True,text=True,check=True).stdout)["streams"][0]
a, b = s["avg_frame_rate"].split("/"); fps = float(a) / float(b)
png = subprocess.run(["ffmpeg","-v","error","-i",src,"-frames:v","1","-f","image2pipe","-vcodec","png","-"],capture_output=True,check=True).stdout
H, W = cv2.imdecode(np.frombuffer(png, np.uint8), 1).shape[:2]; h, w = H // 2, W // 2
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
rd = subprocess.Popen(["ffmpeg","-v","error","-i",src,"-vf",f"fps={fps}","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
wr = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","60","-i","-","-i",src,"-map","0:v","-map","1:a:0?",
                       "-c:v","libx264","-crf","15","-preset","fast","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k",dst],stdin=subprocess.PIPE)
def nxt():
    r = rd.stdout.read(W * H * 3); return np.frombuffer(r, np.uint8).reshape(H, W, 3) if len(r) == W * H * 3 else None
gray = lambda f: cv2.cvtColor(cv2.resize(f, (w, h), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2GRAY)
up = lambda q: cv2.resize(q, (W, H)) * 2
f0, n, i = nxt(), 0, 0; g0 = gray(f0)
while f0 is not None:
    f1 = nxt(); A = B = None; cut = f1 is None
    if f1 is not None: g1 = gray(f1); cut = cv2.absdiff(g0, g1).mean() > 28
    while n * fps / 60 < i + 1 - 1e-6:
        t = n * fps / 60 - i
        if t < 1e-3 or cut: o = f0
        else:
            if A is None: A, B = up(dis.calc(g0, g1, None)), up(dis.calc(g1, g0, None))
            R = dict(interpolation=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            o = cv2.addWeighted(cv2.remap(f0, xx - t * A[..., 0], yy - t * A[..., 1], **R), 1 - t, cv2.remap(f1, xx - (1 - t) * B[..., 0], yy - (1 - t) * B[..., 1], **R), t, 0)
        wr.stdin.write(o.tobytes()); n += 1
    f0, i = f1, i + 1
    if f1 is not None: g0 = g1
wr.stdin.close(); wr.wait(); print(f"{dst}: {i} frames at {fps:g} -> {n} at 60")
