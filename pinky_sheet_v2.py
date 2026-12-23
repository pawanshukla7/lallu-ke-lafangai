#!/usr/bin/env python3
# Builds PINKY character turnaround sheet as SVG -> rendered to PNG by rsvg-convert.
# No text, no watermark. Plain white background.

SKIN    = "url(#skinG)"
SKIN_D  = "#A96B45"
HAIR    = "url(#hairG)"
WHITE   = "url(#whiteG)"
IRIS    = "url(#irisG)"
PUPIL   = "#140B06"
FROCK   = "url(#frockG)"
FROCK_D = "#C93E7C"
RIBBON  = "url(#ribbonG)"
RIBBON_D= "#6A2F84"
OUT     = "#241610"
MOUTH   = "#6E2B2B"
TONGUE  = "#EF6A7A"
BLUSH   = "url(#blushG)"
SW = 3.4

DEF = """<defs>
<linearGradient id="skinG" x1="0" y1="0" x2="0.85" y2="1">
<stop offset="0%" stop-color="#F2C095"/><stop offset="55%" stop-color="#C8895F"/><stop offset="100%" stop-color="#A96B45"/>
</linearGradient>
<linearGradient id="hairG" x1="0" y1="0" x2="0.7" y2="1">
<stop offset="0%" stop-color="#3B2B23"/><stop offset="100%" stop-color="#0E0907"/>
</linearGradient>
<linearGradient id="whiteG" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#FFFFFF"/><stop offset="100%" stop-color="#DFE7EB"/>
</linearGradient>
<radialGradient id="irisG" cx="35%" cy="28%" r="72%">
<stop offset="0%" stop-color="#8C5226"/><stop offset="100%" stop-color="#321906"/>
</radialGradient>
<linearGradient id="frockG" x1="0" y1="0" x2="0.55" y2="1">
<stop offset="0%" stop-color="#FFB4D6"/><stop offset="55%" stop-color="#F368A6"/><stop offset="100%" stop-color="#C93E7C"/>
</linearGradient>
<linearGradient id="ribbonG" x1="0" y1="0" x2="1" y2="1">
<stop offset="0%" stop-color="#C77AE0"/><stop offset="100%" stop-color="#7D3C98"/>
</linearGradient>
<radialGradient id="blushG" cx="50%" cy="50%" r="50%">
<stop offset="0%" stop-color="#E57373" stop-opacity="0.8"/><stop offset="100%" stop-color="#E57373" stop-opacity="0"/>
</radialGradient>
<radialGradient id="shadowG" cx="50%" cy="50%" r="50%">
<stop offset="0%" stop-color="#000000" stop-opacity="0.30"/><stop offset="100%" stop-color="#000000" stop-opacity="0"/>
</radialGradient>
</defs>"""

SHADOW = '<ellipse cx="160" cy="434" rx="74" ry="13" fill="url(#shadowG)" stroke="none"/>'

def st(extra=""):
    parts = ['stroke-linejoin="round"', 'stroke-linecap="round"']
    if 'stroke-width=' not in extra:
        parts.append(f'stroke-width="{SW}"')
    if 'stroke=' not in extra:
        parts.append(f'stroke="{OUT}"')
    return " ".join(parts) + " " + extra

def ell(cx, cy, rx, ry, fill, extra=""):
    f = '' if 'fill=' in extra else f'fill="{fill}"'
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" {f} {st(extra)}/>'

def rect(x, y, w, h, rx, fill, extra=""):
    f = '' if 'fill=' in extra else f'fill="{fill}"'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" {f} {st(extra)}/>'

def path(d, fill, extra=""):
    f = '' if 'fill=' in extra else f'fill="{fill}"'
    return f'<path d="{d}" {f} {st(extra)}/>'

def line(x1, y1, x2, y2, color=OUT, width=3, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" {extra}/>'

# ---------------------------------------------------------------- EYES
def big_eye(cx, cy, rx, ry, ix=None, iy=None, sr=6, lid=0):
    ix = cx if ix is None else ix
    iy = cy + 2 if iy is None else iy
    s = (ell(cx, cy, rx, ry, WHITE) +
         ell(ix, iy, rx*0.68, ry*0.74, IRIS) +
         ell(ix, iy, rx*0.36, ry*0.46, PUPIL) +
         f'<circle cx="{ix-rx*0.28}" cy="{iy-ry*0.34}" r="{sr}" fill="{WHITE}" stroke="none"/>')
    # upper eyelid (for annoyed / confident)
    if lid:
        s += path(f"M {cx-rx-1},{cy} Q {cx},{cy-ry-2} {cx+rx+1},{cy} "
                  f"L {cx+rx+1},{cy-ry*lid} Q {cx},{cy-ry*lid-ry*0.4} {cx-rx-1},{cy-ry*lid} Z", SKIN)
        s += path(f"M {cx-rx-1},{cy-ry*lid} Q {cx},{cy-ry*lid-ry*0.4} {cx+rx+1},{cy-ry*lid}",
                  "none", 'fill="none" stroke-width="3"')
    # eyelashes
    s += path(f"M {cx-rx},{cy-ry*0.55} L {cx-rx-5},{cy-ry*0.95}", "none", 'fill="none" stroke-width="2.5"')
    s += path(f"M {cx+rx},{cy-ry*0.55} L {cx+rx+5},{cy-ry*0.95}", "none", 'fill="none" stroke-width="2.5"')
    return s

def closed_eye(cx, cy, rx):
    s = path(f"M {cx-rx},{cy+2} Q {cx},{cy-13} {cx+rx},{cy+2}", "none", 'fill="none" stroke-width="4"')
    s += path(f"M {cx-rx},{cy-2} L {cx-rx-4},{cy-6}", "none", 'fill="none" stroke-width="2.5"')
    s += path(f"M {cx+rx},{cy-2} L {cx+rx+4},{cy-6}", "none", 'fill="none" stroke-width="2.5"')
    return s

# ---------------------------------------------------------------- FROCK / BODY
def body(pose="normal", back=False):
    s = ""
    # arms behind frock
    if pose == "hips":
        s += rect(92, 206, 18, 36, 9, SKIN)
        s += line(101, 242, 124, 272, OUT, 20)
        s += line(101, 242, 124, 272, SKIN, 14)
        s += ell(126, 274, 12, 10, SKIN)
        s += rect(210, 206, 18, 36, 9, SKIN)
        s += line(219, 242, 196, 272, OUT, 20)
        s += line(219, 242, 196, 272, SKIN, 14)
        s += ell(194, 274, 12, 10, SKIN)
    else:
        s += rect(96, 206, 19, 72, 9, SKIN)
        s += ell(105, 282, 13, 13, SKIN)
        s += rect(205, 206, 19, 72, 9, SKIN)
        s += ell(215, 282, 13, 13, SKIN)
    s += rect(147, 166, 26, 24, 8, SKIN)
    # frock
    frock = ("M 122,180 L 198,180 C 212,196 222,252 230,312 "
             "Q 160,326 90,312 C 98,252 108,196 122,180 Z")
    s += path(frock, FROCK)
    s += '<ellipse cx="134" cy="212" rx="18" ry="26" fill="#FFFFFF" stroke="none" opacity="0.13"/>'
    s += '<ellipse cx="196" cy="268" rx="10" ry="30" fill="#FFFFFF" stroke="none" opacity="0.07"/>'
    # hem band
    s += path("M 91,302 Q 160,316 229,302 L 230,312 Q 160,326 90,312 Z", FROCK_D)
    # puff sleeves
    s += ell(112, 190, 16, 14, FROCK)
    s += ell(208, 190, 16, 14, FROCK)
    if back:
        s += path("M 148,184 Q 160,196 172,184", "none", 'fill="none" stroke="%s" stroke-width="3"' % FROCK_D)
        # bow at back
        s += path("M 160,196 L 146,188 L 146,206 Z", RIBBON_D)
        s += path("M 160,196 L 174,188 L 174,206 Z", RIBBON_D)
        s += ell(160, 196, 5, 5, RIBBON)
    else:
        # white collar
        s += path("M 138,182 Q 160,198 182,182 L 176,176 Q 160,190 144,176 Z", WHITE)
        # chest bow
        s += path("M 160,200 L 144,191 L 144,209 Z", RIBBON)
        s += path("M 160,200 L 176,191 L 176,209 Z", RIBBON)
        s += ell(160, 200, 5, 5, RIBBON_D)
    # legs
    s += rect(128, 314, 20, 66, 10, SKIN)
    s += rect(172, 314, 20, 66, 10, SKIN)
    # white shoes
    s += rect(114, 378, 46, 28, 14, WHITE)
    s += rect(160, 378, 46, 28, 14, WHITE)
    s += line(120, 402, 154, 402, "#BDBDBD", 2.5)
    s += line(166, 402, 200, 402, "#BDBDBD", 2.5)
    return s

# ---------------------------------------------------------------- PONYTAILS
def pony_left():
    # black ponytail hanging to the left, with purple ribbon tie
    s = path("M 104,92 C 78,84 60,98 58,124 C 56,148 63,172 74,188 "
             "C 84,174 88,152 86,130 C 84,110 92,100 106,108 Z", HAIR)
    s += path("M 96,92 L 108,90 L 110,103 L 98,105 Z", RIBBON)
    s += path("M 98,103 L 92,118 L 102,114 Z", RIBBON)
    s += path("M 106,103 L 114,117 L 108,111 Z", RIBBON_D)
    return s

def pony_right():
    return '<g transform="translate(320,0) scale(-1,1)">' + pony_left() + '</g>'

HAIR_FRONT = ("M 96,122 C 94,68 122,44 160,44 C 198,44 226,68 224,122 "
              "C 216,104 206,96 196,94 Q 188,106 178,94 Q 168,106 160,94 "
              "Q 152,106 142,94 Q 132,106 122,94 C 112,98 102,108 96,122 Z")

# ---------------------------------------------------------------- FACE
def face(expr="happy"):
    s = ""
    # brows
    if expr == "annoyed":
        s += line(112, 86, 150, 98, OUT, 6)
        s += line(170, 98, 208, 86, OUT, 6)
    elif expr == "surprised":
        s += path("M 112,84 Q 132,68 152,84", "none", 'fill="none" stroke-width="5"')
        s += path("M 168,84 Q 188,68 208,84", "none", 'fill="none" stroke-width="5"')
    elif expr == "thinking":
        s += path("M 112,88 Q 130,74 150,84", "none", 'fill="none" stroke-width="5"')
        s += line(172, 90, 208, 84, OUT, 5)
    elif expr == "confident":
        s += line(112, 94, 150, 88, OUT, 6)
        s += line(170, 84, 208, 88, OUT, 6)
    else:
        s += path("M 114,88 Q 132,78 150,88", "none", 'fill="none" stroke-width="5"')
        s += path("M 170,88 Q 188,78 206,88", "none", 'fill="none" stroke-width="5"')

    # eyes
    if expr == "laughing":
        s += closed_eye(132, 120, 19)
        s += closed_eye(188, 120, 19)
    elif expr == "surprised":
        s += big_eye(132, 118, 20, 26, sr=5)
        s += big_eye(188, 118, 20, 26, sr=5)
    elif expr == "thinking":
        s += big_eye(132, 118, 18, 23, ix=124, iy=110, sr=5)
        s += big_eye(188, 118, 18, 23, ix=180, iy=110, sr=5)
    elif expr == "annoyed":
        s += big_eye(132, 120, 18, 21, lid=0.42, sr=5)
        s += big_eye(188, 120, 18, 21, lid=0.42, sr=5)
    elif expr == "confident":
        s += big_eye(132, 120, 18, 21, lid=0.28, sr=5)
        s += big_eye(188, 120, 18, 21, lid=0.28, sr=5)
    else:
        s += big_eye(132, 120, 18, 23)
        s += big_eye(188, 120, 18, 23)

    # nose
    s += ell(160, 144, 5, 5, SKIN)

    # blush
    if expr in ("laughing", "happy", "confident"):
        s += f'<ellipse cx="110" cy="142" rx="10" ry="6" fill="{BLUSH}" stroke="none" opacity="0.55"/>'
        s += f'<ellipse cx="210" cy="142" rx="10" ry="6" fill="{BLUSH}" stroke="none" opacity="0.55"/>'

    # mouth
    if expr == "laughing":
        s += path("M 132,156 Q 160,204 188,156 Z", MOUTH)
        s += path("M 136,157 Q 160,172 184,157 L 181,168 Q 160,182 139,168 Z", WHITE, 'stroke-width="2.5"')
        s += ell(160, 184, 11, 6, TONGUE, 'stroke="none"')
    elif expr == "happy":
        s += path("M 136,156 Q 160,192 184,156 Z", MOUTH)
        s += path("M 139,157 Q 160,169 181,157 L 178,165 Q 160,176 142,165 Z", WHITE, 'stroke-width="2.5"')
        s += ell(160, 178, 8, 5, TONGUE, 'stroke="none"')
    elif expr == "surprised":
        s += ell(160, 168, 9, 12, MOUTH)
        s += path("M 154,160 Q 160,164 166,160", "none", 'fill="none" stroke-width="2" stroke="%s"' % WHITE)
    elif expr == "thinking":
        s += path("M 150,168 Q 160,162 170,168", "none", 'fill="none" stroke-width="4"')
        s += path("M 164,164 Q 170,166 170,172", "none", 'fill="none" stroke-width="2.5"')
    elif expr == "annoyed":
        s += path("M 142,172 Q 160,162 178,172", "none", 'fill="none" stroke-width="4"')
    else:  # confident — smirk
        s += path("M 142,162 Q 162,174 184,158", "none", 'fill="none" stroke-width="4"')
        s += path("M 182,158 Q 188,156 190,160", "none", 'fill="none" stroke-width="3"')
    return s

def head_front(expr="happy", bangs=True):
    s = ""
    s += ell(96, 126, 11, 15, SKIN)
    s += ell(224, 126, 11, 15, SKIN)
    s += ell(160, 116, 64, 63, SKIN)
    s += '<ellipse cx="134" cy="98" rx="28" ry="19" fill="#FFFFFF" stroke="none" opacity="0.11"/>'
    s += path(HAIR_FRONT if bangs else HAIR_FRONT, HAIR)
    s += path("M 116,74 Q 138,58 160,60", "none", 'fill="none" stroke="#6A4A38" stroke-width="3" opacity="0.5"')
    s += path("M 180,64 Q 198,72 208,88", "none", 'fill="none" stroke="#6A4A38" stroke-width="2.5" opacity="0.4"')
    s += face(expr)
    return s

def front_figure(expr="happy", pose="normal"):
    return SHADOW + body(pose) + pony_left() + pony_right() + head_front(expr)

# ---------------------------------------------------------------- 3/4 VIEW
def figure_34():
    s = SHADOW + body()
    # far ponytail tucked behind, near ponytail full
    s += '<g transform="translate(4,6) scale(0.82)">' + pony_left() + '</g>'
    s += pony_right()
    # head turned right
    s += ell(110, 126, 10, 14, SKIN)
    s += ell(164, 116, 58, 63, SKIN)
    s += '<g transform="translate(4,0)">' + path(HAIR_FRONT, HAIR) + '</g>'
    s += path("M 130,88 Q 142,80 154,90", "none", 'fill="none" stroke-width="5"')
    s += path("M 180,88 Q 192,80 206,90", "none", 'fill="none" stroke-width="5"')
    s += big_eye(142, 118, 13, 20, ix=146, sr=4)
    s += big_eye(194, 118, 18, 23, ix=197, sr=5)
    s += ell(178, 144, 5, 5, SKIN)
    s += path("M 176,148 Q 180,151 184,148", "none", 'fill="none" stroke-width="2" stroke="%s"' % SKIN_D)
    s += path("M 216,150 Q 222,156 214,162", "none", 'fill="none" stroke-width="2.5"')
    s += path("M 150,160 Q 170,174 190,160", "none", 'fill="none" stroke-width="4"')
    s += rect(161, 160, 7, 8, 2, WHITE)
    s += rect(169, 160, 7, 8, 2, WHITE)
    return s

# ---------------------------------------------------------------- SIDE VIEW
def figure_side():
    s = SHADOW
    # body profile
    s += rect(130, 206, 18, 72, 9, SKIN)
    s += ell(139, 282, 13, 13, SKIN)
    s += rect(176, 206, 18, 72, 9, SKIN)
    s += ell(185, 282, 13, 13, SKIN)
    s += rect(147, 166, 24, 24, 8, SKIN)
    frock = ("M 126,180 L 198,180 C 212,198 222,254 230,312 "
             "Q 178,326 102,312 C 110,254 114,198 126,180 Z")
    s += path(frock, FROCK)
    s += path("M 103,302 Q 166,316 229,302 L 230,312 Q 166,326 102,312 Z", FROCK_D)
    s += ell(120, 190, 15, 13, FROCK)
    s += ell(204, 190, 15, 13, FROCK)
    s += rect(140, 314, 19, 66, 9, SKIN)
    s += rect(172, 314, 19, 66, 9, SKIN)
    s += rect(128, 378, 44, 28, 14, WHITE)
    s += rect(160, 378, 44, 28, 14, WHITE)
    # ponytail attached at the back of the head
    s += '<g transform="translate(18,2)">' + pony_left() + '</g>'
    # head profile facing right
    head = ("M 118,118 C 116,72 146,52 178,60 C 197,65 205,80 205,99 "
            "C 205,109 209,115 216,122 C 221,127 220,133 212,136 "
            "C 208,138 209,143 207,148 C 211,152 209,158 204,163 "
            "C 197,175 176,183 154,183 C 130,183 116,158 118,140 Z")
    s += path(head, SKIN)
    s += ell(146, 130, 9, 13, SKIN)
    s += path("M 144,127 Q 148,132 146,136", "none", 'fill="none" stroke-width="2"')
    hair = ("M 112,120 C 108,66 142,44 178,52 C 196,56 206,72 206,94 "
            "L 196,82 L 200,68 L 188,80 L 182,66 L 170,80 L 158,68 "
            "L 150,82 L 138,72 L 134,86 C 124,92 116,104 112,120 Z")
    s += path(hair, HAIR)
    s += big_eye(188, 112, 12, 17, ix=191, sr=4)
    s += path("M 176,92 Q 188,86 200,94", "none", 'fill="none" stroke-width="5"')
    s += path("M 212,130 Q 215,131 216,133", "none", 'fill="none" stroke-width="2.5"')
    s += path("M 204,150 Q 209,152 213,149", "none", 'fill="none" stroke-width="3"')
    return s

# ---------------------------------------------------------------- BACK VIEW
def figure_back():
    s = SHADOW + body(back=True)
    # neck + full hair mass with soft fringe edge
    s += rect(147, 166, 26, 24, 8, SKIN)
    hair = ("M 92,120 C 90,66 120,44 160,44 C 200,44 230,66 228,120 "
            "C 222,134 212,140 202,142 Q 192,150 182,142 Q 172,150 160,142 "
            "Q 148,150 138,142 Q 128,150 118,142 C 108,140 98,134 92,120 Z")
    s += path(hair, HAIR)
    # two ponytails hanging down over the back
    s += '<g transform="translate(-6,10)">' + pony_left() + '</g>'
    s += '<g transform="translate(326,10) scale(-1,1)">' + pony_left() + '</g>'
    return s

# ---------------------------------------------------------------- ASSEMBLE
CELL_W, CELL_H = 340, 470
MARGIN, ROW_GAP = 40, 30
W = 6 * CELL_W + 2 * MARGIN
H = 2 * CELL_H + ROW_GAP + 2 * MARGIN

top = [front_figure("happy"), figure_34(), figure_side(), figure_back()]
bottom = [front_figure("laughing"), front_figure("annoyed"), front_figure("thinking"),
          front_figure("surprised"), front_figure("happy"), front_figure("confident", pose="hips")]

def row_placed(items):
    n = len(items)
    total = n * CELL_W
    gap = (W - 2 * MARGIN - total) / (n + 1)
    out = []
    for i, art in enumerate(items):
        x = MARGIN + gap + i * (CELL_W + gap)
        out.append(f'<g transform="translate({x:.1f},0)">{art}</g>')
    return "".join(out)

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       DEF,
       f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
       f'<g transform="translate(0,{MARGIN})">' + row_placed(top) + '</g>',
       f'<g transform="translate(0,{MARGIN + CELL_H + ROW_GAP})">' + row_placed(bottom) + '</g>',
       '</svg>']

out = "/data/user/0/ai.antigem/files/home/projects/PINKY_turnaround_painterly.svg"
open(out, "w").write("\n".join(svg))
print(out)
