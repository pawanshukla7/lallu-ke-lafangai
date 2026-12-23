#!/usr/bin/env python3
"""Lallu Ke Lafangai - 'Bhonpu Aur Jalebi Ka Kissa' animated scene.
Renders 1920x1080 @ 24fps from the exact character vectors, then muxes
original synthesized music + comedic SFX. No voice audio (TTS unavailable)."""
import os, sys, math, random, struct, wave, subprocess, shutil

BASE = "/data/user/0/ai.antigem/files/home/projects"
TMP = "/data/user/0/ai.antigem/files/usr/tmp/lallu_scene"
sys.path.insert(0, BASE)
import lallu_sheet_v2 as L
import pinky_sheet_v2 as P
import golu_sheet as G
import bhonpu_sheet as B

FPS, DURATION, W, H = 24, 10, 1920, 1080
NFRAMES = FPS * DURATION
os.makedirs(TMP, exist_ok=True)

# ---- combined defs (all character gradients + scenery gradients) -----------
EXTRA_DEFS = """<linearGradient id="skyG" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#6EC6F0"/><stop offset="60%" stop-color="#BFE9FF"/><stop offset="100%" stop-color="#F3FBFF"/>
</linearGradient>
<linearGradient id="groundG" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#8CC63F"/><stop offset="100%" stop-color="#5B9A2E"/>
</linearGradient>
<linearGradient id="pathG" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#E6C68C"/><stop offset="100%" stop-color="#C9A46A"/>
</linearGradient>
<linearGradient id="roofG" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#D9A05B"/><stop offset="100%" stop-color="#9C6B2F"/>
</linearGradient>
<linearGradient id="wallG" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#EFD9B0"/><stop offset="100%" stop-color="#C8A877"/>
</linearGradient>
<linearGradient id="potG" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#7A7A7A"/><stop offset="100%" stop-color="#3C3C3C"/>
</linearGradient>
<linearGradient id="jalebiG" x1="0" y1="0" x2="0.6" y2="1">
<stop offset="0%" stop-color="#FFD257"/><stop offset="100%" stop-color="#E8890B"/>
</linearGradient>
"""

import re
MODS = [(L, "l"), (P, "p"), (G, "g"), (B, "b")]

def collect_defs():
    inner = ""
    global IDS
    IDS = {}
    for m, pfx in MODS:
        d = m.DEF.replace("<defs>", "").replace("</defs>", "")
        ids = re.findall(r'id="([^"]+)"', d)
        IDS[pfx] = ids
        for gid in ids:
            d = d.replace(f'id="{gid}"', f'id="{pfx}_{gid}"')
        inner += d
    return EXTRA_DEFS + inner

DEFS = "<defs>" + collect_defs() + "</defs>"

def fix(art, pfx):
    for gid in IDS[pfx]:
        art = art.replace(f'url(#{gid})', f'url(#{pfx}_{gid})')
    return art

def LF(*a, **k): return fix(L.front_figure(*a, **k), "l")
def PF(*a, **k): return fix(P.front_figure(*a, **k), "p")
def GF(*a, **k): return fix(G.front_figure(*a, **k), "g")
def BF(*a, **k): return fix(B.front_figure(*a, **k), "b")

# ---- hand-painted-style village backdrop ----------------------------------
def cloud(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="0.95">'
            '<ellipse cx="0" cy="0" rx="52" ry="26" fill="#FFFFFF"/>'
            '<ellipse cx="-34" cy="8" rx="34" ry="19" fill="#FFFFFF"/>'
            '<ellipse cx="36" cy="9" rx="38" ry="20" fill="#FFFFFF"/>'
            '<ellipse cx="6" cy="-16" rx="34" ry="22" fill="#FFFFFF"/></g>')

def tree(x, y, s, dark=False):
    c1 = "#3E8E41" if dark else "#5CB85C"
    c2 = "#2E6B32" if dark else "#3E8E41"
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-9" y="0" width="18" height="86" rx="6" fill="#8B5E34" stroke="#5D3A1A" stroke-width="3"/>'
            f'<ellipse cx="0" cy="-18" rx="66" ry="52" fill="{c2}"/>'
            f'<ellipse cx="-26" cy="-40" rx="46" ry="40" fill="{c1}"/>'
            f'<ellipse cx="30" cy="-36" rx="48" ry="42" fill="{c1}"/>'
            f'<ellipse cx="0" cy="-58" rx="44" ry="36" fill="{c1}"/>'
            '<circle cx="-30" cy="-48" r="5" fill="#FFD257" opacity="0.8"/>'
            '<circle cx="26" cy="-30" r="4" fill="#FF8A80" opacity="0.8"/></g>')

def hut(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-78" y="0" width="156" height="104" rx="6" fill="url(#wallG)" stroke="#7A5A34" stroke-width="3"/>'
            '<path d="M -96,2 L 0,-62 L 96,2 Z" fill="url(#roofG)" stroke="#6E4A22" stroke-width="3"/>'
            '<path d="M -86,4 L 0,-54 L 86,4" fill="none" stroke="#B37B3E" stroke-width="2" opacity="0.7"/>'
            '<rect x="-16" y="34" width="32" height="70" rx="3" fill="#6E4A22" stroke="#4A3118" stroke-width="3"/>'
            '<rect x="-52" y="22" width="24" height="26" rx="3" fill="#87CEEB" stroke="#6E4A22" stroke-width="2"/>'
            '<rect x="30" y="22" width="24" height="26" rx="3" fill="#87CEEB" stroke="#6E4A22" stroke-width="2"/>'
            '<path d="M -78,104 Q -60,112 -42,104" fill="none" stroke="#FFFFFF" stroke-width="3" opacity="0.7"/>'
            '</g>')

def jalebi(cx, cy, r):
    return (f'<g transform="translate({cx},{cy})">'
            f'<circle r="{r}" fill="url(#jalebiG)" stroke="#C26A05" stroke-width="2"/>'
            f'<path d="M {-r*0.6},0 Q 0,{-r*0.7} {r*0.6},0 Q 0,{r*0.7} {-r*0.6},0" fill="none" stroke="#FFB433" stroke-width="3"/>'
            f'<circle cx="{-r*0.25}" cy="{-r*0.3}" r="{r*0.14}" fill="#FFFFFF" opacity="0.45" stroke="none"/></g>')

def stall(x, y, s):
    awning = "".join(
        f'<path d="M {-120+i*40},-118 L {-80+i*40},-118 L {-84+i*40},-86 L {-124+i*40},-86 Z" '
        f'fill="{"#FF6B6B" if i%2==0 else "#FFFFFF"}" stroke="#C62828" stroke-width="1.5"/>'
        for i in range(6))
    jalebis = "".join(jalebi(a, b, r) for a, b, r in
                      [(-72,-24,18),(-34,-30,20),(8,-22,17),(48,-30,19),(86,-24,16),(-50,-2,15),(-8,2,17),(36,0,16),(76,2,14)])
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-130" y="0" width="260" height="120" rx="8" fill="#A66B3A" stroke="#6E4A22" stroke-width="4"/>'
            '<rect x="-130" y="34" width="260" height="12" fill="#C98A50"/>'
            '<rect x="-124" y="-120" width="10" height="120" fill="#8B5E34"/>'
            '<rect x="114" y="-120" width="10" height="120" fill="#8B5E34"/>'
            + awning +
            '<ellipse cx="0" cy="-4" rx="112" ry="26" fill="url(#potG)" stroke="#222" stroke-width="4"/>'
            '<ellipse cx="0" cy="-8" rx="100" ry="20" fill="#5A5A5A" stroke="#333" stroke-width="2"/>'
            + jalebis +
            '<path d="M -70,-60 Q -58,-78 -46,-60" fill="none" stroke="#FFFFFF" stroke-width="3" opacity="0.5"/>'
            '<path d="M 40,-66 Q 52,-84 64,-66" fill="none" stroke="#FFFFFF" stroke-width="3" opacity="0.5"/>'
            '</g>')

def background():
    s = '<rect x="-700" y="-500" width="3400" height="2000" fill="url(#skyG)"/>'
    s += '<circle cx="1560" cy="150" r="78" fill="#FFF3B0" opacity="0.9"/>'
    s += '<circle cx="1560" cy="150" r="54" fill="#FFE082"/>'
    s += cloud(380, 170, 1.1) + cloud(1020, 120, 0.85) + cloud(1820, 230, 1.0)
    s += '<path d="M -700,620 Q -200,470 300,590 Q 800,470 1300,570 Q 1800,450 2700,580 L 2700,900 L -700,900 Z" fill="#9CCC65" opacity="0.65"/>'
    s += hut(120, 470, 1.25) + hut(620, 500, 0.95) + hut(2060, 480, 1.1)
    s += tree(-60, 560, 1.35, True) + tree(520, 600, 0.9) + tree(1500, 500, 1.1, True) + tree(2380, 560, 1.3)
    s += '<rect x="-700" y="700" width="3400" height="900" fill="url(#groundG)"/>'
    s += '<path d="M -700,1040 Q 300,900 960,980 Q 1600,1050 2700,940 L 2700,1280 L -700,1280 Z" fill="url(#pathG)"/>'
    for x, y in [(160,940),(430,1010),(1290,1030),(1740,990),(2200,1060)]:
        s += f'<ellipse cx="{x}" cy="{y}" rx="46" ry="10" fill="#000" opacity="0.08"/>'
    for x, y, c in [(240,880,"#FF8A80"),(300,900,"#FFD257"),(1180,900,"#FFF"),(1880,930,"#FF8A80"),(1960,910,"#FFD257")]:
        s += f'<circle cx="{x}" cy="{y}" r="7" fill="{c}" stroke="#4CAF50" stroke-width="2"/>'
    s += stall(1180, 900, 1.15)
    return s

# ---- character placement helpers ------------------------------------------
def place(art, x, y, sc=1, extra=""):
    return f'<g transform="translate({x},{y}) scale({sc}) {extra}">{art}</g>'

BLINK = ('<ellipse cx="132" cy="121" rx="21" ry="12" fill="#C88451" stroke="#241610" stroke-width="2"/>'
         '<ellipse cx="188" cy="121" rx="21" ry="12" fill="#C88451" stroke="#241610" stroke-width="2"/>')

def talk_expr(frame, a, b, period=4):
    return a if (frame // period) % 2 == 0 else b

# ---- shots -----------------------------------------------------------------
def cam(zoom, cx, cy):
    return f'translate({960-cx*zoom:.2f},{540-cy*zoom:.2f}) scale({zoom})'

def scene_for_frame(i):
    t = i / FPS
    if t < 2.0:      # establishing
        pan = (t / 2.0) * 180
        return cam(1.0, 820 + pan, 560), (
            place(LF("happy"), 1320, 600, 0.62) +
            place(PF("happy"), 1520, 600, 0.62) +
            place(GF("happy"), 1720, 600, 0.62) +
            place(BF("happy"), 1900, 600, 0.55)
        )
    if t < 5.0:      # medium - arrival & talk
        le = talk_expr(i, "happy", "laughing")
        pe = talk_expr(i + 2, "confident", "happy")
        ge = talk_expr(i + 1, "happy", "laughing")
        blink = BLINK if i % 55 in (0, 1) else ""
        return cam(1.35, 1020, 600), (
            place(LF(le) + blink, 300, 480) +
            place(PF(pe), 720, 480) +
            place(GF(ge), 1140, 480) +
            place(BF("happy"), 1560, 480, 0.95)
        )
    if t < 7.0:      # close-up funny dialogue
        le = talk_expr(i, "happy", "laughing", 3)
        pe = talk_expr(i + 1, "confident", "laughing", 3)
        return cam(1.7, 950, 600), (
            place(LF(le), 700, 470) +
            place(PF(pe), 1180, 470)
        )
    if t < 8.6:      # Bhonpu steals jalebi and runs
        rx = 1500 + (t - 7.0) / 1.6 * 360
        sq = "scale(1.06,0.94)" if i % 8 < 4 else "scale(0.94,1.06)"
        blink = BLINK if i % 40 in (0, 1) else ""
        return cam(1.3, 1080, 600), (
            place(LF("surprised") + blink, 300, 480) +
            place(PF("annoyed"), 720, 480) +
            place(GF("shocked"), 1140, 480) +
            place(BF("happy", "run"), rx, 500, 0.9, sq)
        )
    # group laugh
    sq = "scale(1.05,0.95)" if i % 12 < 6 else "scale(0.97,1.03)"
    return cam(1.4, 1000, 600), (
        place(LF("laughing") + sq, 280, 480) +
        place(PF("laughing") + sq, 700, 480) +
        place(GF("laughing") + sq, 1120, 480) +
        place(BF("laughing") + sq, 1540, 490, 0.92)
    )

def render_frame(i):
    transform, actors = scene_for_frame(i)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           + DEFS +
           f'<g transform="{transform}">' + background() + actors + '</g></svg>')
    sp = f"{TMP}/s_{i:05d}.svg"
    pp = f"{TMP}/f_{i:05d}.png"
    open(sp, "w").write(svg)
    subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), sp, "-o", pp], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.remove(sp)

# ---- audio: original music + comedic SFX ----------------------------------
def make_audio(path):
    sr = 22050
    n = int(sr * DURATION)
    buf = [0.0] * n

    def tone(start, dur, freq, amp, kind="sine", glide=None):
        a = max(0, int(start * sr)); b = min(n, int((start + dur) * sr))
        for k in range(a, b):
            tt = (k - a) / sr
            f = freq if glide is None else freq + (glide - freq) * (tt / dur)
            ph = 2 * math.pi * f * tt
            v = math.sin(ph)
            if kind == "square":
                v = 1.0 if v >= 0 else -1.0
            env = min(1.0, tt / 0.012) * max(0.0, 1 - tt / dur)
            buf[k] += amp * v * env

    # cheerful arpeggio
    notes = [523,659,784,659,587,698,880,698,523,659,784,988,880,784,659,587]
    for j, f in enumerate(notes):
        tone(j * 0.25, 0.23, f, 0.10)
        tone(j * 0.25, 0.23, f * 2, 0.025)
    for j in range(20):
        tone(j * 0.5, 0.4, [131,165,175,147][j % 4], 0.055, "sine")
    # sizzle (jalebi frying)
    random.seed(7)
    for k in range(0, int(2.0 * sr)):
        buf[k] += random.uniform(-1, 1) * 0.022 * (1 - k / (2.0 * sr))
    # comic bleat
    for j in range(3):
        tone(7.2 + j * 0.32, 0.26, 430 - j * 25, 0.13, "sine", glide=300)
    # pop / boing
    tone(8.55, 0.18, 900, 0.16, "sine", glide=180)
    # sparkle during group laugh
    for j, f in enumerate([784, 988, 1175, 988, 784]):
        tone(9.0 + j * 0.18, 0.16, f, 0.07)

    peak = max(1e-6, max(abs(v) for v in buf))
    pcm = b"".join(struct.pack("<h", int(max(-1, min(1, v / peak * 0.9)) * 32767)) for v in buf)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm)

def main():
    print("Rendering frames...", flush=True)
    for i in range(NFRAMES):
        render_frame(i)
        if i % 24 == 0:
            print(f"  frame {i}/{NFRAMES}", flush=True)
    audio = f"{TMP}/audio.wav"
    make_audio(audio)
    out = f"{BASE}/Lallu_Ke_Lafangai_scene.mp4"
    cmd = ["ffmpeg", "-y", "-framerate", str(FPS), "-i", f"{TMP}/f_%05d.png",
           "-i", audio, "-c:v", "libx264", "-preset", "fast", "-crf", "20",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-shortest", out]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("OUT", out, os.path.getsize(out))

if __name__ == "__main__":
    main()
