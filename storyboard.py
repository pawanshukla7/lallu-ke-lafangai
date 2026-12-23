#!/usr/bin/env python3
"""9-scene shot storyboard for Episode 01 - uses the exact locked character vectors."""
import sys
BASE = "/data/user/0/ai.antigem/files/home/projects"
sys.path.insert(0, BASE)
import scene_anim as S
import support_cast as SC

PW, PH = 640, 360

def J(expr="happy"): return SC.jhunjhun(expr, "front")
def H(expr="happy"): return SC.halwai(expr, "front")

def cot():
    return ('<g transform="translate(360,760)">'
            '<rect x="-120" y="-30" width="300" height="26" rx="8" fill="#C9A46A" stroke="#7A5A34" stroke-width="5"/>'
            '<path d="M -110,-4 L -118,80 M 160,-4 L 168,80" stroke="#8B5E34" stroke-width="10"/>'
            '<path d="M -120,-30 L 180,-30" stroke="#8B5E34" stroke-width="6"/>'
            '<ellipse cx="30" cy="-40" rx="120" ry="24" fill="#FFF" stroke="#CCC" stroke-width="3"/>'
            '</g>')

def big_laddu(x, y, r):
    return (f'<g transform="translate({x},{y})"><circle r="{r}" fill="url(#jalebiG)" stroke="#C26A05" stroke-width="6"/>'
            f'<path d="M {-r*0.6},0 Q 0,{-r*0.7} {r*0.6},0 Q 0,{r*0.7} {-r*0.6},0" fill="none" stroke="#FFB433" stroke-width="8"/>'
            f'<circle cx="{-r*0.25}" cy="{-r*0.3}" r="{r*0.16}" fill="#FFF" opacity="0.45"/></g>')

def robot_box(x, y):
    return (f'<g transform="translate({x},{y})">'
            '<rect x="-90" y="-120" width="180" height="220" rx="10" fill="#C49A6C" stroke="#6E4A22" stroke-width="6"/>'
            '<rect x="-60" y="-90" width="120" height="70" rx="8" fill="#7FC7E8" stroke="#3A6D8A" stroke-width="5"/>'
            '<circle cx="-30" cy="-55" r="12" fill="#FFF"/><circle cx="30" cy="-55" r="12" fill="#FFF"/>'
            '<rect x="-70" y="40" width="140" height="50" rx="6" fill="#A9784A" stroke="#6E4A22" stroke-width="4"/>'
            '<path d="M -90,-120 Q 0,-160 90,-120" fill="none" stroke="#FF6B6B" stroke-width="8"/>'
            '</g>')

def balloon(x, y):
    return (f'<g transform="translate({x},{y})"><ellipse cy="-70" rx="40" ry="50" fill="#FF6B6B" stroke="#B71C1C" stroke-width="4"/>'
            '<path d="M 0,-20 Q -12,20 0,60" fill="none" stroke="#B71C1C" stroke-width="3"/>'
            '<ellipse cx="-12" cy="-90" rx="10" ry="16" fill="#FFF" opacity="0.5" stroke="none"/></g>')

def rope(x1,y1,x2,y2):
    return f'<path d="M {x1},{y1} Q {(x1+x2)/2},{(y1+y2)/2+80} {x2},{y2}" fill="none" stroke="#8B5E34" stroke-width="7"/>'

def panel(n, content, caption):
    label = (f'<rect x="8" y="8" width="92" height="30" rx="6" fill="#1A1A1A" opacity="0.78"/>'
             f'<text x="20" y="29" fill="#FFFFFF" font-family="sans-serif" font-size="18" font-weight="bold">SCENE {n:02d}</text>')
    return (f'<g transform="translate({(n-1)%3*PW},{(n-1)//3*PH})">'
            f'<svg width="{PW}" height="{PH}" viewBox="0 0 1920 1080">'
            + S.DEFS + SC.DEF + S.background() + content
            + label + '</svg></g>')

scenes = []

# 01 — morning, Lallu tumbles off the cot
c = cot() + S.place(S.LF("shocked"), 900, 460, 1.0, "rotate(24,160,240)")
c += '<circle cx="1560" cy="150" r="60" fill="#FFE082"/>'
scenes.append(c)

# 02 — friends under the tree
c = (S.place(S.PF("happy"), 620, 480) + S.place(S.GF("eating"), 980, 480)
     + S.place(S.LF("happy"), 320, 480) + S.place(S.BF("happy"), 1340, 480, 0.92))
scenes.append(c)

# 03 — the sweet stall and the giant decorative laddu
c = big_laddu(1320, 700, 130)
c += (S.place(H("happy"), 1050, 470, 0.95) + S.place(S.LF("surprised"), 380, 480)
      + S.place(S.GF("shocked"), 700, 480) + S.place(S.PF("confident"), 1580, 480))
scenes.append(c)

# 04 — building the robot from cardboard
c = ('<g transform="translate(960,760)"><rect x="-240" y="-40" width="480" height="60" rx="8" fill="#A9744F" stroke="#6E4A22" stroke-width="6"/>'
     '<rect x="-180" y="-110" width="120" height="80" fill="#C49A6C" stroke="#6E4A22" stroke-width="5"/>'
     '<rect x="60" y="-90" width="140" height="60" fill="#7FC7E8" stroke="#3A6D8A" stroke-width="5"/></g>')
c += (S.place(S.LF("happy"), 380, 480) + S.place(S.PF("confused"), 720, 480)
      + S.place(S.GF("happy"), 1180, 480) + S.place(S.BF("laughing"), 1540, 490, 0.9))
scenes.append(c)

# 05 — robot gag, head pops off
c = robot_box(960, 620)
c += (S.place(S.LF("shocked"), 960, 300, 0.75) + S.place(H("surprised"), 1560, 470, 0.92)
      + S.place(S.PF("annoyed"), 420, 480) + S.place(S.GF("confused"), 700, 480))
scenes.append(c)

# 06 — Bhonpu sniffs the laddu, bell catches a balloon
c = big_laddu(1180, 760, 95) + balloon(1520, 380)
c += (S.place(S.BF("chewing"), 1450, 480, 0.95) + S.place(S.PF("annoyed"), 620, 480)
      + S.place(S.LF("surprised"), 320, 480) + S.place(S.GF("shocked"), 950, 480))
scenes.append(c)

# 07 — rescue with rope and net
c = rope(760, 360, 1480, 520)
c += ('<ellipse cx="1480" cy="540" rx="120" ry="70" fill="none" stroke="#8B5E34" stroke-width="6" opacity="0.8"/>')
c += (S.place(S.BF("shocked", "jump"), 1450, 250, 0.9) + S.place(S.PF("confident"), 700, 480)
      + S.place(S.LF("happy"), 320, 480) + S.place(S.GF("shocked"), 1120, 480))
scenes.append(c)

# 08 — the truth and the lesson
c = (S.place(H("happy"), 960, 450, 1.05) + S.place(S.LF("happy"), 340, 480)
     + S.place(S.PF("happy"), 680, 480) + S.place(S.GF("happy"), 1360, 480)
     + S.place(S.BF("happy"), 1680, 490, 0.85))
scenes.append(c)

# 09 — final punchline, everyone laughs
c = (S.place(S.LF("laughing"), 300, 480) + S.place(S.PF("laughing"), 700, 480)
     + S.place(S.GF("laughing"), 1100, 480) + S.place(S.BF("laughing"), 1500, 490, 0.92)
     + big_laddu(1780, 820, 60))
scenes.append(c)

svgs = []
for i, content in enumerate(scenes, 1):
    svgs.append(panel(i, content, ""))

out = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW*3}" height="{PH*3}" viewBox="0 0 {PW*3} {PH*3}">'
       '<rect width="100%" height="100%" fill="#FFFFFF"/>'
       + "".join(svgs) + '</svg>')
p = f"{BASE}/Episode01_Storyboard.svg"
open(p, "w").write(out)
print(p)
