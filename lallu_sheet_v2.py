#!/usr/bin/env python3
# Builds LALLU character turnaround sheet as SVG -> rendered to PNG by rsvg-convert.
# No text, no watermark. Plain white background.

SKIN   = "url(#skinG)"
HAIR   = "url(#hairG)"
WHITE  = "url(#whiteG)"
IRIS   = "url(#irisG)"
PUPIL  = "#140B06"
SHIRT  = "url(#shirtG)"
SHIRTD = "#DEA500"
SHORTS = "url(#shortsG)"
SHORTD = "#0D5EA8"
SHOE   = "url(#shoeG)"
OUT    = "#241610"
MOUTH  = "#6E2B2B"
TONGUE = "#EF6A7A"
BLUSH  = "url(#blushG)"
SWEAT  = "#81D4FA"
SW = 3.4

DEF = """<defs>
<linearGradient id="skinG" x1="0" y1="0" x2="0.85" y2="1">
<stop offset="0%" stop-color="#F2C095"/><stop offset="55%" stop-color="#C88451"/><stop offset="100%" stop-color="#A2663C"/>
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
<linearGradient id="shirtG" x1="0" y1="0" x2="0.8" y2="1">
<stop offset="0%" stop-color="#FFE75A"/><stop offset="60%" stop-color="#FFD400"/><stop offset="100%" stop-color="#DEA500"/>
</linearGradient>
<linearGradient id="shortsG" x1="0" y1="0" x2="0.7" y2="1">
<stop offset="0%" stop-color="#5CC0FF"/><stop offset="60%" stop-color="#1E88E5"/><stop offset="100%" stop-color="#0D5EA8"/>
</linearGradient>
<linearGradient id="shoeG" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#FF7070"/><stop offset="100%" stop-color="#BE2222"/>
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

# ---------------------------------------------------------------- BODY (front-like)
def body_front(back=False):
    s = ""
    # arms (behind torso)
    s += rect(94, 206, 20, 72, 10, SKIN)
    s += ell(104, 282, 14, 14, SKIN)
    s += rect(206, 206, 20, 72, 10, SKIN)
    s += ell(216, 282, 14, 14, SKIN)
    # neck
    s += rect(146, 168, 28, 22, 8, SKIN)
    # shirt + sleeves
    s += rect(106, 180, 108, 104, 30, SHIRT)
    s += rect(88, 182, 30, 32, 12, SHIRT)
    s += rect(202, 182, 30, 32, 12, SHIRT)
    s += '<ellipse cx="132" cy="210" rx="16" ry="24" fill="#FFFFFF" stroke="none" opacity="0.12"/>'
    if back:
        s += line(160, 190, 160, 278, SHIRTD, 3, 'opacity="0.7"')
        s += path("M 142,183 Q 160,197 178,183", "none", 'stroke="%s" stroke-width="3" fill="none"' % SHIRTD)
    else:
        s += path("M 142,183 Q 160,197 178,183", "none", 'stroke="%s" stroke-width="3" fill="none"' % SHIRTD)
    # shorts
    s += rect(108, 280, 50, 58, 14, SHORTS)
    s += rect(162, 280, 50, 58, 14, SHORTS)
    s += '<ellipse cx="126" cy="298" rx="9" ry="16" fill="#FFFFFF" stroke="none" opacity="0.13"/>'
    s += '<ellipse cx="180" cy="298" rx="9" ry="16" fill="#FFFFFF" stroke="none" opacity="0.13"/>'
    s += path("M 112,290 Q 160,298 208,290", "none", 'stroke="%s" stroke-width="3" fill="none"' % SHORTD)
    if back:
        s += path("M 120,306 Q 132,306 136,318", "none", 'stroke="%s" stroke-width="2.5" fill="none"' % SHORTD)
        s += path("M 200,306 Q 188,306 184,318", "none", 'stroke="%s" stroke-width="2.5" fill="none"' % SHORTD)
    # legs
    s += rect(122, 334, 20, 58, 10, SKIN)
    s += rect(178, 334, 20, 58, 10, SKIN)
    # sneakers + white soles + laces
    s += rect(110, 386, 44, 28, 14, SHOE)
    s += rect(166, 386, 44, 28, 14, SHOE)
    s += rect(108, 408, 48, 9, 4, WHITE)
    s += rect(164, 408, 48, 9, 4, WHITE)
    s += '<ellipse cx="124" cy="394" rx="11" ry="5" fill="#FFFFFF" stroke="none" opacity="0.28"/>'
    s += '<ellipse cx="180" cy="394" rx="11" ry="5" fill="#FFFFFF" stroke="none" opacity="0.28"/>'
    s += line(124, 397, 138, 397, "#FFFFFF", 3)
    s += line(180, 397, 194, 397, "#FFFFFF", 3)
    return s

# ---------------------------------------------------------------- EYES
def big_eye(cx, cy, rx, ry, ix=None, iy=None, sr=6):
    ix = cx if ix is None else ix
    iy = cy + 2 if iy is None else iy
    return (ell(cx, cy, rx, ry, WHITE) +
            ell(ix, iy, rx*0.68, ry*0.74, IRIS) +
            ell(ix, iy, rx*0.36, ry*0.46, PUPIL) +
            f'<circle cx="{ix-rx*0.28}" cy="{iy-ry*0.34}" r="{sr}" fill="{WHITE}" stroke="none"/>')

def closed_eye(cx, cy, rx):
    return path(f"M {cx-rx},{cy+2} Q {cx},{cy-13} {cx+rx},{cy+2}", "none", 'fill="none" stroke-width="4"')

# ---------------------------------------------------------------- FACE (front variants)
def face_front(expr="neutral"):
    s = ""
    # eyebrows
    if expr == "angry":
        s += line(112, 88, 150, 100, OUT, 6)
        s += line(170, 100, 208, 88, OUT, 6)
    elif expr == "surprised":
        s += path("M 112,86 Q 132,72 152,86", "none", 'fill="none" stroke-width="5"')
        s += path("M 168,86 Q 188,72 208,86", "none", 'fill="none" stroke-width="5"')
    elif expr == "scared":
        s += line(112, 98, 150, 82, OUT, 6)
        s += line(170, 82, 208, 98, OUT, 6)
    elif expr in ("happy", "laughing"):
        s += path("M 112,84 Q 132,74 152,86", "none", 'fill="none" stroke-width="5"')
        s += path("M 168,86 Q 188,74 208,84", "none", 'fill="none" stroke-width="5"')
    else:
        s += path("M 114,90 Q 132,82 150,90", "none", 'fill="none" stroke-width="5"')
        s += path("M 170,90 Q 188,82 206,90", "none", 'fill="none" stroke-width="5"')

    # eyes
    if expr == "laughing":
        s += closed_eye(132, 120, 20)
        s += closed_eye(188, 120, 20)
    elif expr == "surprised":
        s += big_eye(132, 118, 20, 26, sr=5)
        s += big_eye(188, 118, 20, 26, sr=5)
    elif expr == "scared":
        s += big_eye(132, 118, 20, 25, sr=5)
        s += big_eye(188, 118, 20, 25, sr=5)
    elif expr == "angry":
        s += big_eye(132, 120, 17, 19, sr=5)
        s += big_eye(188, 120, 17, 19, sr=5)
    else:
        s += big_eye(132, 120, 18, 23)
        s += big_eye(188, 120, 18, 23)

    # nose
    s += ell(160, 144, 5, 5, SKIN)

    # cheeks / blush
    if expr in ("angry", "happy", "laughing"):
        s += f'<ellipse cx="110" cy="142" rx="10" ry="6" fill="{BLUSH}" stroke="none" opacity="0.55"/>'
        s += f'<ellipse cx="210" cy="142" rx="10" ry="6" fill="{BLUSH}" stroke="none" opacity="0.55"/>'

    # mouth + teeth
    if expr == "happy":
        s += path("M 134,156 Q 160,192 186,156 Z", MOUTH)
        s += path("M 137,157 Q 160,169 183,157 L 180,165 Q 160,176 140,165 Z", WHITE, 'stroke-width="2.5"')
        s += ell(160, 178, 9, 5, TONGUE, 'stroke="none"')
    elif expr == "laughing":
        s += path("M 130,154 Q 160,204 190,154 Z", MOUTH)
        s += path("M 134,155 Q 160,170 186,155 L 183,166 Q 160,180 137,166 Z", WHITE, 'stroke-width="2.5"')
        s += ell(160, 182, 11, 6, TONGUE, 'stroke="none"')
    elif expr == "surprised":
        s += ell(160, 168, 9, 12, MOUTH)
        s += path("M 154,160 Q 160,164 166,160", "none", 'fill="none" stroke-width="2" stroke="%s"' % WHITE)
    elif expr == "scared":
        s += path("M 148,166 Q 154,158 160,166 Q 166,174 172,166", "none", 'fill="none" stroke-width="4"')
        s += f'<path d="M 226,96 Q 233,110 226,116 Q 219,110 226,96 Z" fill="{SWEAT}" stroke="{OUT}" stroke-width="2"/>'
    elif expr == "angry":
        s += path("M 140,172 Q 160,158 180,172", "none", 'fill="none" stroke-width="5"')
        s += rect(150, 169, 7, 6, 2, WHITE)
        s += rect(158, 169, 7, 6, 2, WHITE)
    else:  # neutral / front view
        s += path("M 140,158 Q 160,172 180,158", "none", 'fill="none" stroke-width="4"')
        s += rect(151, 158, 8, 9, 2, WHITE)
        s += rect(160, 158, 8, 9, 2, WHITE)
    return s

HAIR_FRONT = ("M 98,116 C 96,66 124,44 160,44 C 196,44 224,66 222,116 "
              "C 216,98 208,90 198,88 L 206,68 L 190,82 L 184,64 L 172,82 "
              "L 160,64 L 148,82 L 136,67 L 130,84 L 116,74 L 122,90 "
              "C 112,94 102,104 98,116 Z")

def head_front(expr="neutral"):
    s = ""
    s += ell(96, 124, 12, 16, SKIN)
    s += ell(224, 124, 12, 16, SKIN)
    s += path("M 92,122 Q 96,130 100,122", "none", 'fill="none" stroke-width="2"')
    s += path("M 220,122 Q 224,130 228,122", "none", 'fill="none" stroke-width="2"')
    s += ell(160, 116, 66, 65, SKIN)
    s += '<ellipse cx="134" cy="98" rx="30" ry="20" fill="#FFFFFF" stroke="none" opacity="0.11"/>'
    s += path(HAIR_FRONT, HAIR)
    s += path("M 114,76 Q 138,58 162,60", "none", 'fill="none" stroke="#6A4A38" stroke-width="3" opacity="0.55"')
    s += path("M 178,64 Q 198,72 208,88", "none", 'fill="none" stroke="#6A4A38" stroke-width="2.5" opacity="0.45"')
    s += face_front(expr)
    return s

# ---------------------------------------------------------------- 3/4 VIEW
def figure_34():
    s = SHADOW
    s += body_front()
    # head turned to viewer's right
    s += ell(104, 126, 11, 15, SKIN)
    s += ell(168, 116, 60, 65, SKIN)
    s += '<g transform="translate(6,0)">' + path(HAIR_FRONT, HAIR) + '</g>'
    # brows
    s += path("M 126,88 Q 138,80 150,90", "none", 'fill="none" stroke-width="5"')
    s += path("M 178,88 Q 190,80 204,90", "none", 'fill="none" stroke-width="5"')
    # far eye (smaller) + near eye
    s += big_eye(140, 118, 13, 20, ix=144, sr=4)
    s += big_eye(192, 118, 18, 23, ix=195, sr=5)
    # nose, offset toward the turned side
    s += ell(176, 144, 5, 5, SKIN)
    s += path("M 174,148 Q 178,151 182,148", "none", 'fill="none" stroke-width="2" stroke="%s"' % "#A9663C")
    # jaw hint on the turned side
    s += path("M 214,150 Q 220,156 212,162", "none", 'fill="none" stroke-width="2.5"')
    # mouth
    s += path("M 148,160 Q 168,174 188,160", "none", 'fill="none" stroke-width="4"')
    s += rect(159, 160, 7, 8, 2, WHITE)
    s += rect(167, 160, 7, 8, 2, WHITE)
    return s

# ---------------------------------------------------------------- SIDE VIEW
def figure_side():
    s = SHADOW
    # body profile
    s += rect(128, 206, 18, 72, 9, SKIN)
    s += ell(137, 282, 13, 13, SKIN)
    s += rect(176, 206, 18, 72, 9, SKIN)
    s += ell(185, 282, 13, 13, SKIN)
    s += rect(146, 168, 24, 22, 8, SKIN)
    s += rect(126, 180, 68, 104, 26, SHIRT)
    s += rect(120, 182, 26, 30, 11, SHIRT)
    s += rect(174, 182, 26, 30, 11, SHIRT)
    s += path("M 146,184 Q 160,196 174,184", "none", 'fill="none" stroke="%s" stroke-width="3"' % SHIRTD)
    s += rect(128, 280, 42, 58, 13, SHORTS)
    s += rect(158, 282, 42, 58, 13, SHORTS)
    s += rect(140, 334, 18, 58, 9, SKIN)
    s += rect(174, 334, 18, 58, 9, SKIN)
    s += rect(126, 386, 42, 28, 13, SHOE)
    s += rect(162, 386, 44, 28, 13, SHOE)
    s += rect(124, 408, 46, 9, 4, WHITE)
    s += rect(160, 408, 48, 9, 4, WHITE)
    # head profile (facing right) — rounded nose and defined chin
    head = ("M 118,118 C 116,72 146,52 178,60 C 197,65 205,80 205,99 "
            "C 205,109 209,115 216,122 C 221,127 220,133 212,136 "
            "C 208,138 209,143 207,148 C 211,152 209,158 204,163 "
            "C 197,175 176,183 154,183 C 130,183 116,158 118,140 Z")
    s += path(head, SKIN)
    # simple ear on the back of the head
    s += ell(146, 130, 9, 13, SKIN)
    s += path("M 144,127 Q 148,132 146,136", "none", 'fill="none" stroke-width="2"')
    # hair over back/top with spiky fringe
    hair = ("M 112,120 C 108,66 142,46 178,54 C 196,58 206,72 206,94 "
            "L 196,82 L 200,68 L 188,80 L 182,66 L 170,80 L 158,68 "
            "L 150,82 L 138,72 L 134,86 C 124,92 116,104 112,120 Z")
    s += path(hair, HAIR)
    # one eye + brow
    s += big_eye(188, 112, 12, 17, ix=191, sr=4)
    s += path("M 176,92 Q 188,86 200,94", "none", 'fill="none" stroke-width="5"')
    # nostril + small mouth line (no beak-like teeth)
    s += path("M 212,130 Q 215,131 216,133", "none", 'fill="none" stroke-width="2.5"')
    s += path("M 204,150 Q 209,152 213,149", "none", 'fill="none" stroke-width="3"')
    return s

# ---------------------------------------------------------------- BACK VIEW
def figure_back():
    s = SHADOW + body_front(back=True)
    # ears peeking
    s += ell(96, 124, 11, 15, SKIN)
    s += ell(224, 124, 11, 15, SKIN)
    # neck
    s += rect(146, 168, 28, 22, 8, SKIN)
    # hair covers whole back of head, jagged lower edge
    hair = ("M 92,118 C 90,64 120,44 160,44 C 200,44 230,64 228,118 "
            "C 222,132 214,138 206,140 L 214,150 L 198,144 L 194,154 "
            "L 180,146 L 174,156 L 160,146 L 146,156 L 140,146 "
            "L 126,154 L 122,144 L 106,150 L 114,140 C 104,136 96,128 92,118 Z")
    s += path(hair, HAIR)
    return s

# ---------------------------------------------------------------- ASSEMBLE
def front_figure(expr="neutral"):
    return SHADOW + body_front() + head_front(expr)

CELL_W, CELL_H = 340, 470
MARGIN, ROW_GAP = 40, 30
W = 5 * CELL_W + 2 * MARGIN
H = 2 * CELL_H + ROW_GAP + 2 * MARGIN

top = [front_figure("neutral"), figure_34(), figure_side(), figure_back()]
bottom = [front_figure("happy"), front_figure("angry"), front_figure("surprised"),
          front_figure("scared"), front_figure("laughing")]

def row_placed(items):
    n = len(items)
    cell = CELL_W
    total = n * cell
    gap = (W - 2 * MARGIN - total) / (n + 1)
    out = []
    for i, art in enumerate(items):
        x = MARGIN + gap + i * (cell + gap)
        out.append(f'<g transform="translate({x:.1f},0)">{art}</g>')
    return "".join(out)

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       DEF,
       f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
       f'<g transform="translate(0,{MARGIN})">' + row_placed(top) + '</g>',
       f'<g transform="translate(0,{MARGIN + CELL_H + ROW_GAP})">' + row_placed(bottom) + '</g>',
       '</svg>']

out = "/data/user/0/ai.antigem/files/home/projects/LALLU_turnaround_painterly.svg"
open(out, "w").write("\n".join(svg))
print(out)
