#!/usr/bin/env python3
# GOLU — original 8-year-old chubby Indian village boy.
# Painterly 2D TV model sheet, plain white background, no text/watermark.

OUT   = "#241610"
SKIN  = "url(#skinG)"
HAIR  = "url(#hairG)"
WHITE = "url(#whiteG)"
IRIS  = "url(#irisG)"
PUPIL = "#140B06"
SHIRT = "url(#shirtG)"
SHORTS= "url(#shortsG)"
SANDAL= "url(#sandalG)"
BLUSH = "url(#blushG)"
MOUTH = "#6E2B2B"
TONGUE= "#EF6A7A"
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
<stop offset="0%" stop-color="#9BE39A"/><stop offset="55%" stop-color="#4CAF50"/><stop offset="100%" stop-color="#2E7D32"/>
</linearGradient>
<linearGradient id="shortsG" x1="0" y1="0" x2="0.7" y2="1">
<stop offset="0%" stop-color="#FFC46B"/><stop offset="55%" stop-color="#FB8C00"/><stop offset="100%" stop-color="#D96000"/>
</linearGradient>
<linearGradient id="sandalG" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#A5836B"/><stop offset="100%" stop-color="#5D4037"/>
</linearGradient>
<radialGradient id="blushG" cx="50%" cy="50%" r="50%">
<stop offset="0%" stop-color="#E57373" stop-opacity="0.75"/><stop offset="100%" stop-color="#E57373" stop-opacity="0"/>
</radialGradient>
<radialGradient id="shadowG" cx="50%" cy="50%" r="50%">
<stop offset="0%" stop-color="#000000" stop-opacity="0.30"/><stop offset="100%" stop-color="#000000" stop-opacity="0"/>
</radialGradient>
</defs>"""

SHADOW = '<ellipse cx="160" cy="434" rx="76" ry="13" fill="url(#shadowG)" stroke="none"/>'

def st(extra=""):
    parts = ['stroke-linejoin="round"', 'stroke-linecap="round"']
    if 'stroke-width=' not in extra: parts.append(f'stroke-width="{SW}"')
    if 'stroke=' not in extra: parts.append(f'stroke="{OUT}"')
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
         ell(ix, iy, rx*0.70, ry*0.76, IRIS) +
         ell(ix, iy, rx*0.38, ry*0.48, PUPIL) +
         f'<circle cx="{ix-rx*0.30}" cy="{iy-ry*0.36}" r="{sr}" fill="#FFFFFF" stroke="none"/>')
    if lid:
        s += path(f"M {cx-rx-1},{cy} Q {cx},{cy-ry-2} {cx+rx+1},{cy} "
                  f"L {cx+rx+1},{cy-ry*lid} Q {cx},{cy-ry*lid-ry*0.35} {cx-rx-1},{cy-ry*lid} Z", SKIN)
        s += path(f"M {cx-rx-1},{cy-ry*lid} Q {cx},{cy-ry*lid-ry*0.35} {cx+rx+1},{cy-ry*lid}",
                  "none", 'fill="none" stroke-width="3"')
    return s

def closed_eye(cx, cy, rx):
    return path(f"M {cx-rx},{cy+2} Q {cx},{cy-13} {cx+rx},{cy+2}", "none", 'fill="none" stroke-width="4"')

# ---------------------------------------------------------------- BODY
def body(back=False):
    s = ""
    # short chubby arms behind the belly
    s += rect(92, 210, 24, 62, 12, SKIN)
    s += ell(104, 274, 15, 14, SKIN)
    s += rect(204, 210, 24, 62, 12, SKIN)
    s += ell(216, 274, 15, 14, SKIN)
    s += rect(146, 166, 28, 24, 8, SKIN)
    # round green T-shirt (belly)
    shirt = ("M 130,180 L 190,180 C 220,190 228,250 222,288 "
             "Q 160,302 98,288 C 92,250 100,190 130,180 Z")
    s += path(shirt, SHIRT)
    s += ell(112, 190, 17, 15, SHIRT)
    s += ell(208, 190, 17, 15, SHIRT)
    s += '<ellipse cx="132" cy="212" rx="18" ry="26" fill="#FFFFFF" stroke="none" opacity="0.12"/>'
    if back:
        s += path("M 142,183 Q 160,197 178,183", "none", 'fill="none" stroke="#2E7D32" stroke-width="3"')
        s += line(160, 192, 160, 284, "#2E7D32", 3, 'opacity="0.6"')
    else:
        s += path("M 142,183 Q 160,197 178,183", "none", 'fill="none" stroke="#2E7D32" stroke-width="3"')
    # orange shorts
    s += rect(104, 284, 56, 56, 16, SHORTS)
    s += rect(160, 284, 56, 56, 16, SHORTS)
    s += path("M 108,294 Q 160,302 212,294", "none", 'fill="none" stroke="#D96000" stroke-width="3"')
    s += '<ellipse cx="124" cy="302" rx="10" ry="15" fill="#FFFFFF" stroke="none" opacity="0.12"/>'
    s += '<ellipse cx="180" cy="302" rx="10" ry="15" fill="#FFFFFF" stroke="none" opacity="0.12"/>'
    # short chubby legs
    s += rect(126, 336, 22, 52, 11, SKIN)
    s += rect(172, 336, 22, 52, 11, SKIN)
    # brown sandals with straps
    s += rect(114, 386, 46, 24, 11, SANDAL)
    s += rect(160, 386, 46, 24, 11, SANDAL)
    s += line(120, 396, 154, 392, "#4E342E", 4)
    s += line(166, 396, 200, 392, "#4E342E", 4)
    s += line(124, 404, 150, 402, "#D7A87E", 3, 'opacity="0.7"')
    s += line(170, 404, 196, 402, "#D7A87E", 3, 'opacity="0.7"')
    return s

# ---------------------------------------------------------------- HAIR / HEAD
HAIR_FRONT = ("M 94,114 C 92,64 122,42 160,42 C 198,42 228,64 226,114 "
              "C 218,98 208,90 198,88 Q 188,100 178,88 Q 168,100 160,88 "
              "Q 152,100 142,88 Q 132,100 122,88 C 112,92 102,102 94,114 Z")

def head_shape():
    return ("M 160,50 C 205,50 232,80 232,120 C 232,140 226,152 214,160 "
            "C 206,172 190,182 160,182 C 130,182 114,172 106,160 "
            "C 94,152 88,140 88,120 C 88,80 115,50 160,50 Z")

# ---------------------------------------------------------------- FACE
def face(expr="happy"):
    s = ""
    # brows
    if expr == "confused":
        s += path("M 112,84 Q 130,72 150,88", "none", 'fill="none" stroke-width="5"')
        s += line(170, 96, 208, 92, OUT, 5)
    elif expr == "shocked":
        s += path("M 112,80 Q 132,64 152,80", "none", 'fill="none" stroke-width="5"')
        s += path("M 168,80 Q 188,64 208,80", "none", 'fill="none" stroke-width="5"')
    elif expr == "sleepy":
        s += path("M 114,94 Q 132,88 150,94", "none", 'fill="none" stroke-width="4"')
        s += path("M 170,94 Q 188,88 206,94", "none", 'fill="none" stroke-width="4"')
    else:
        s += path("M 114,88 Q 132,78 150,88", "none", 'fill="none" stroke-width="5"')
        s += path("M 170,88 Q 188,78 206,88", "none", 'fill="none" stroke-width="5"')

    # eyes
    if expr == "laughing":
        s += closed_eye(132, 122, 20)
        s += closed_eye(188, 122, 20)
    elif expr == "shocked":
        s += big_eye(132, 118, 21, 27, sr=5)
        s += big_eye(188, 118, 21, 27, sr=5)
    elif expr == "confused":
        s += big_eye(132, 118, 19, 24, ix=140, sr=5)
        s += big_eye(188, 118, 19, 24, ix=196, sr=5)
    elif expr == "sleepy":
        s += big_eye(132, 120, 19, 24, lid=0.62, sr=5)
        s += big_eye(188, 120, 19, 24, lid=0.62, sr=5)
    else:  # happy / eating
        s += big_eye(132, 120, 19, 24)
        s += big_eye(188, 120, 19, 24)

    # nose
    s += ell(160, 146, 5, 5, SKIN)

    # blush (plump cheeks)
    s += f'<ellipse cx="112" cy="146" rx="16" ry="11" fill="{BLUSH}" stroke="none"/>'
    s += f'<ellipse cx="208" cy="146" rx="16" ry="11" fill="{BLUSH}" stroke="none"/>'

    # mouth
    if expr == "laughing":
        s += path("M 132,158 Q 160,206 188,158 Z", MOUTH)
        s += path("M 136,159 Q 160,174 184,159 L 181,170 Q 160,184 139,170 Z", WHITE, 'stroke-width="2.5"')
        s += ell(160, 186, 11, 6, TONGUE, 'stroke="none"')
    elif expr == "eating":
        s += path("M 134,157 Q 160,198 186,157 Z", MOUTH)
        s += path("M 138,158 Q 160,170 182,158 L 179,166 Q 160,178 141,166 Z", WHITE, 'stroke-width="2.5"')
        s += ell(160, 174, 13, 10, "#D98E3A", 'stroke-width="2.5"')
        s += ell(158, 171, 7, 4, "#EAAE64", 'stroke="none"')
        s += ell(196, 160, 3, 3, "#D98E3A", 'stroke="none"')
    elif expr == "shocked":
        s += ell(160, 170, 10, 13, MOUTH)
        s += path("M 154,162 Q 160,166 166,162", "none", 'fill="none" stroke-width="2" stroke="#FFFFFF"')
    elif expr == "confused":
        s += path("M 148,170 Q 154,162 160,170 Q 166,178 172,168", "none", 'fill="none" stroke-width="4"')
    elif expr == "sleepy":
        s += ell(160, 170, 6, 8, MOUTH)
    else:
        s += path("M 140,160 Q 160,176 180,160", "none", 'fill="none" stroke-width="4"')
    return s

def head_front(expr="happy"):
    s = ""
    s += ell(92, 128, 13, 17, SKIN)
    s += ell(228, 128, 13, 17, SKIN)
    s += path(head_shape(), SKIN)
    s += '<ellipse cx="134" cy="100" rx="30" ry="20" fill="#FFFFFF" stroke="none" opacity="0.10"/>'
    s += path(HAIR_FRONT, HAIR)
    s += path("M 116,76 Q 138,58 162,60", "none", 'fill="none" stroke="#6A4A38" stroke-width="3" opacity="0.5"')
    s += path("M 180,64 Q 198,72 208,88", "none", 'fill="none" stroke="#6A4A38" stroke-width="2.5" opacity="0.4"')
    s += face(expr)
    return s

def front_figure(expr="happy"):
    return SHADOW + body() + head_front(expr)

# ---------------------------------------------------------------- 3/4
def figure_34():
    s = SHADOW + body()
    s += ell(106, 130, 12, 16, SKIN)
    s += '<g transform="translate(4,0)">' + path(head_shape(), SKIN) + '</g>'
    s += '<g transform="translate(4,0)">' + path(HAIR_FRONT, HAIR) + '</g>'
    s += path("M 128,88 Q 140,80 152,90", "none", 'fill="none" stroke-width="5"')
    s += path("M 180,88 Q 192,80 206,90", "none", 'fill="none" stroke-width="5"')
    s += big_eye(142, 120, 14, 21, ix=146, sr=4)
    s += big_eye(194, 120, 19, 24, ix=197, sr=5)
    s += ell(178, 146, 5, 5, SKIN)
    s += path("M 176,150 Q 180,153 184,150", "none", 'fill="none" stroke-width="2" stroke="#A2663C"')
    s += path("M 216,152 Q 222,158 214,164", "none", 'fill="none" stroke-width="2.5"')
    s += f'<ellipse cx="116" cy="148" rx="14" ry="10" fill="{BLUSH}" stroke="none"/>'
    s += f'<ellipse cx="206" cy="148" rx="14" ry="10" fill="{BLUSH}" stroke="none"/>'
    s += path("M 150,162 Q 170,178 190,162", "none", 'fill="none" stroke-width="4"')
    return s

# ---------------------------------------------------------------- SIDE
def figure_side():
    s = SHADOW
    s += rect(132, 210, 22, 64, 11, SKIN)
    s += ell(143, 276, 14, 13, SKIN)
    s += rect(176, 210, 22, 64, 11, SKIN)
    s += ell(187, 276, 14, 13, SKIN)
    s += rect(146, 166, 28, 24, 8, SKIN)
    shirt = ("M 128,180 L 194,180 C 220,192 226,252 222,290 "
             "Q 164,304 104,290 C 100,252 106,192 128,180 Z")
    s += path(shirt, SHIRT)
    s += ell(118, 190, 16, 14, SHIRT)
    s += ell(204, 190, 16, 14, SHIRT)
    s += rect(110, 284, 54, 56, 15, SHORTS)
    s += rect(158, 284, 54, 56, 15, SHORTS)
    s += rect(132, 336, 21, 52, 10, SKIN)
    s += rect(170, 336, 21, 52, 10, SKIN)
    s += rect(118, 386, 46, 24, 11, SANDAL)
    s += rect(160, 386, 46, 24, 11, SANDAL)
    s += line(124, 396, 154, 392, "#4E342E", 4)
    s += line(166, 396, 200, 392, "#4E342E", 4)
    head = ("M 116,120 C 114,74 144,54 176,62 C 195,67 203,82 203,101 "
            "C 203,111 207,117 214,124 C 219,129 218,135 210,138 "
            "C 206,140 207,145 205,150 C 209,154 207,160 202,165 "
            "C 195,177 174,184 152,184 C 128,184 114,158 116,140 Z")
    s += path(head, SKIN)
    s += ell(144, 132, 9, 13, SKIN)
    s += path("M 142,129 Q 146,134 144,138", "none", 'fill="none" stroke-width="2"')
    hair = ("M 110,122 C 106,68 140,46 176,54 C 194,58 203,74 203,96 "
            "L 193,84 L 197,70 L 185,82 L 179,68 L 167,82 L 155,70 "
            "L 147,84 L 135,74 L 131,88 C 121,94 114,106 110,122 Z")
    s += path(hair, HAIR)
    s += big_eye(186, 114, 12, 17, ix=189, sr=4)
    s += path("M 174,94 Q 186,88 198,96", "none", 'fill="none" stroke-width="5"')
    s += f'<ellipse cx="126" cy="150" rx="13" ry="9" fill="{BLUSH}" stroke="none"/>'
    s += path("M 210,132 Q 213,133 214,135", "none", 'fill="none" stroke-width="2.5"')
    s += path("M 202,152 Q 207,154 211,151", "none", 'fill="none" stroke-width="3"')
    return s

# ---------------------------------------------------------------- BACK
def figure_back():
    s = SHADOW + body(back=True)
    hair = ("M 90,122 C 88,66 118,44 160,44 C 202,44 232,66 230,122 "
            "C 224,136 214,142 204,144 Q 194,152 184,144 Q 172,152 160,144 "
            "Q 148,152 136,144 Q 126,152 116,144 C 106,142 96,136 90,122 Z")
    s += path(hair, HAIR)
    return s

# ---------------------------------------------------------------- ASSEMBLE
CELL_W, CELL_H = 340, 470
MARGIN, ROW_GAP = 40, 30
W = 5 * CELL_W + 2 * MARGIN
H = 2 * CELL_H + ROW_GAP + 2 * MARGIN

top = [front_figure("happy"), figure_34(), figure_side(), figure_back()]
bottom = [front_figure("laughing"), front_figure("eating"), front_figure("confused"),
          front_figure("shocked"), front_figure("sleepy")]

def row_placed(items):
    n = len(items)
    total = n * CELL_W
    gap = (W - 2 * MARGIN - total) / (n + 1)
    return "".join(
        f'<g transform="translate({MARGIN + gap + i*(CELL_W+gap):.1f},0)">{art}</g>'
        for i, art in enumerate(items))

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       DEF,
       f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
       f'<g transform="translate(0,{MARGIN})">' + row_placed(top) + '</g>',
       f'<g transform="translate(0,{MARGIN + CELL_H + ROW_GAP})">' + row_placed(bottom) + '</g>',
       '</svg>']

out = "/data/user/0/ai.antigem/files/home/projects/GOLU_turnaround.svg"
open(out, "w").write("\n".join(svg))
print(out)
