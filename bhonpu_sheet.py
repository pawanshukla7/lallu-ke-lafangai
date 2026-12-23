#!/usr/bin/env python3
# BHONPU — adorable funny white baby goat for an Indian children's comedy series.
# Painterly 2D TV model sheet, plain white background, no text/watermark.

OUT   = "#2A1A12"
FUR   = "url(#furG)"
CREAM = "url(#creamG)"
PATCH = "url(#patchG)"
INNER = "#F1B9B9"
HORN  = "#C9A66B"
BELL  = "url(#bellG)"
HOOF  = "#8D6E63"
WHITE = "url(#whiteG)"
IRIS  = "url(#irisG)"
PUPIL = "#140B06"
MOUTH = "#7A3030"
BLUSH = "url(#blushG)"
GRASS = "#7CB342"
SW = 3.2

DEF = """<defs>
<linearGradient id="furG" x1="0" y1="0" x2="0.6" y2="1">
<stop offset="0%" stop-color="#FFFFFF"/><stop offset="65%" stop-color="#F7F4EC"/><stop offset="100%" stop-color="#DED8CB"/>
</linearGradient>
<linearGradient id="creamG" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#FFF8EE"/><stop offset="100%" stop-color="#EADBC8"/>
</linearGradient>
<linearGradient id="patchG" x1="0" y1="0" x2="0.7" y2="1">
<stop offset="0%" stop-color="#C48C60"/><stop offset="100%" stop-color="#8B5E3C"/>
</linearGradient>
<linearGradient id="bellG" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#FF7B6B"/><stop offset="100%" stop-color="#B71C1C"/>
</linearGradient>
<linearGradient id="whiteG" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#FFFFFF"/><stop offset="100%" stop-color="#E4E8EA"/>
</linearGradient>
<radialGradient id="irisG" cx="35%" cy="28%" r="72%">
<stop offset="0%" stop-color="#6E4326"/><stop offset="100%" stop-color="#2A1608"/>
</radialGradient>
<radialGradient id="blushG" cx="50%" cy="50%" r="50%">
<stop offset="0%" stop-color="#E57373" stop-opacity="0.65"/><stop offset="100%" stop-color="#E57373" stop-opacity="0"/>
</radialGradient>
<radialGradient id="shadowG" cx="50%" cy="50%" r="50%">
<stop offset="0%" stop-color="#000000" stop-opacity="0.26"/><stop offset="100%" stop-color="#000000" stop-opacity="0"/>
</radialGradient>
</defs>"""

def sh(extra=""):
    parts = ['stroke-linejoin="round"', 'stroke-linecap="round"']
    if 'stroke-width=' not in extra: parts.append(f'stroke-width="{SW}"')
    if 'stroke=' not in extra: parts.append(f'stroke="{OUT}"')
    return " ".join(parts) + " " + extra

def ell(cx, cy, rx, ry, fill, extra=""):
    f = '' if 'fill=' in extra else f'fill="{fill}"'
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" {f} {sh(extra)}/>'

def rect(x, y, w, h, rx, fill, extra=""):
    f = '' if 'fill=' in extra else f'fill="{fill}"'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" {f} {sh(extra)}/>'

def path(d, fill, extra=""):
    f = '' if 'fill=' in extra else f'fill="{fill}"'
    return f'<path d="{d}" {f} {sh(extra)}/>'

def line(x1, y1, x2, y2, color=OUT, width=3, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" {extra}/>'

# ---------------------------------------------------------------- PARTS
def ear_left():
    outer = ("M 108,112 C 88,108 70,122 62,148 C 55,174 60,202 72,216 "
             "C 84,204 92,184 95,162 C 98,140 103,124 114,118 Z")
    inner = ("M 104,124 C 88,122 76,136 72,154 C 68,172 72,192 78,202 "
             "C 86,190 90,172 92,156 C 94,142 99,132 108,128 Z")
    return path(outer, FUR) + path(inner, INNER, 'stroke-width="2"')

def ear_right():
    return '<g transform="translate(320,0) scale(-1,1)">' + ear_left() + '</g>'

def horn_left():
    return path("M 137,86 Q 129,74 135,62 Q 143,68 146,84 Z", HORN)

def horn_right():
    return '<g transform="translate(320,0) scale(-1,1)">' + horn_left() + '</g>'

def bell():
    s = path("M 130,190 Q 160,206 190,190", "none", 'fill="none" stroke="#B71C1C" stroke-width="8"')
    s += ell(160, 208, 15, 16, BELL)
    s += path("M 146,204 Q 160,210 174,204", "none", 'fill="none" stroke="#8E0000" stroke-width="2.5"')
    s += ell(160, 221, 3.5, 3.5, "#8E0000", 'stroke="none"')
    s += ell(155, 202, 4, 6, "#FFFFFF", 'stroke="none" opacity="0.45"')
    return s

def eye(cx, cy, rx=16, ry=20, ix=None, iy=None, sr=4, lid=0):
    ix = cx if ix is None else ix
    iy = cy + 2 if iy is None else iy
    s = ell(cx, cy, rx, ry, WHITE)
    s += ell(ix, iy, rx*0.68, ry*0.72, IRIS)
    s += ell(ix, iy, rx*0.36, ry*0.44, PUPIL)
    s += f'<circle cx="{ix-rx*0.3}" cy="{iy-ry*0.35}" r="{sr}" fill="#FFFFFF" stroke="none"/>'
    if lid:
        s += path(f"M {cx-rx-1},{cy} Q {cx},{cy-ry-2} {cx+rx+1},{cy} "
                  f"L {cx+rx+1},{cy-ry*lid} Q {cx},{cy-ry*lid-ry*0.3} {cx-rx-1},{cy-ry*lid} Z", FUR)
        s += path(f"M {cx-rx-1},{cy-ry*lid} Q {cx},{cy-ry*lid-ry*0.3} {cx+rx+1},{cy-ry*lid}",
                  "none", 'fill="none" stroke-width="2.5"')
    return s

def closed_eye(cx, cy, rx=16):
    return path(f"M {cx-rx},{cy+2} Q {cx},{cy-12} {cx+rx},{cy+2}", "none", 'fill="none" stroke-width="3.5"')

def tail():
    return path("M 206,252 Q 228,238 234,254 Q 230,270 212,266 Z", FUR)

# ---------------------------------------------------------------- HEAD (front-like)
def head(expr="happy"):
    s = ""
    s += horn_left() + horn_right()
    s += ear_left() + ear_right()
    s += ell(160, 132, 58, 53, FUR)
    s += ell(114, 118, 24, 21, PATCH)          # brown patch 1 (over left eye)
    s += ell(206, 118, 0.1, 0.1, PATCH, 'stroke="none"')
    s += ell(160, 158, 30, 21, CREAM)          # muzzle
    s += path("M 152,150 Q 160,144 168,150 Q 160,158 152,150 Z", "#8D6E63", 'stroke-width="2.5"')
    s += path("M 160,158 L 160,165", "none", 'fill="none" stroke-width="2.5"')
    # eyes
    if expr == "laughing":
        s += closed_eye(134, 122) + closed_eye(186, 122)
    elif expr in ("shocked", "confused"):
        s += eye(134, 120, 18, 23, sr=4) + eye(186, 120, 18, 23, sr=4)
    elif expr == "chewing":
        s += eye(134, 122, 15, 18, lid=0.3, sr=4) + eye(186, 122, 15, 18, lid=0.3, sr=4)
    elif expr == "sleepy":
        s += eye(134, 122, 15, 19, lid=0.6, sr=4) + eye(186, 122, 15, 19, lid=0.6, sr=4)
    else:
        s += eye(134, 122) + eye(186, 122)
    # brows for expressions
    if expr == "confused":
        s += path("M 116,98 Q 132,90 148,100", "none", 'fill="none" stroke-width="4"')
        s += line(174, 102, 204, 96, OUT, 4)
    elif expr == "shocked":
        s += path("M 116,96 Q 134,86 150,96", "none", 'fill="none" stroke-width="4"')
        s += path("M 170,96 Q 186,86 204,96", "none", 'fill="none" stroke-width="4"')
    # blush
    s += f'<ellipse cx="112" cy="150" rx="13" ry="9" fill="{BLUSH}" stroke="none"/>'
    s += f'<ellipse cx="208" cy="150" rx="13" ry="9" fill="{BLUSH}" stroke="none"/>'
    # mouth
    if expr == "laughing":
        s += path("M 142,166 Q 160,196 178,166 Z", MOUTH)
        s += ell(160, 178, 6, 4, "#F48FB1", 'stroke="none"')
    elif expr == "chewing":
        s += path("M 150,166 Q 160,174 170,166", "none", 'fill="none" stroke-width="3"')
        s += path("M 170,166 Q 188,162 196,176", "none", 'fill="none" stroke="%s" stroke-width="4"' % GRASS)
        s += path("M 186,168 Q 196,164 200,172", "none", 'fill="none" stroke="%s" stroke-width="3"' % GRASS)
    elif expr == "shocked":
        s += ell(160, 168, 8, 11, MOUTH)
    elif expr == "confused":
        s += path("M 148,168 Q 154,162 160,168 Q 166,174 172,166", "none", 'fill="none" stroke-width="3.5"')
    else:
        s += path("M 150,166 Q 160,174 170,166", "none", 'fill="none" stroke-width="3.5"')
    return s

# ---------------------------------------------------------------- BODY / LEGS
def legs(mode="stand"):
    def limb(x, y, w, h, color, hoof, angle=0):
        parts = rect(x, y, w, h, 9, color) + rect(x - 2, y + h - 11, w + 4, 14, 6, hoof)
        px, py = x + w / 2, y
        return f'<g transform="rotate({angle},{px},{py})">{parts}</g>' if angle else parts
    if mode == "run":
        return (limb(106, 318, 18, 72, FUR, HOOF, 22) +
                limb(208, 318, 18, 68, FUR, HOOF, -24) +
                limb(134, 316, 20, 80, FUR, HOOF, -32) +
                limb(184, 316, 20, 74, FUR, HOOF, 36))
    if mode == "jump":
        return (limb(110, 312, 18, 54, FUR, HOOF, -30) +
                limb(206, 312, 18, 54, FUR, HOOF, 30) +
                limb(136, 306, 20, 58, FUR, HOOF, -40) +
                limb(184, 306, 20, 58, FUR, HOOF, 40))
    return (limb(116, 314, 18, 78, FUR, HOOF) +
            limb(206, 314, 18, 78, FUR, HOOF) +
            limb(138, 314, 20, 80, FUR, HOOF) +
            limb(182, 314, 20, 80, FUR, HOOF))

def body_front(mode="stand"):
    s = legs(mode)
    s += tail()
    s += ell(160, 270, 56, 62, FUR)
    s += ell(188, 272, 25, 30, PATCH)          # brown patch 2 (on body)
    s += '<ellipse cx="138" cy="248" rx="16" ry="22" fill="#FFFFFF" stroke="none" opacity="0.5"/>'
    s += bell()
    return s

def shadow(cx=160, ry=12, rx=76, cy=414):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#shadowG)" stroke="none"/>'

# ---------------------------------------------------------------- FIGURES
def front_figure(expr="happy", mode="stand"):
    art = body_front(mode) + head(expr)
    if mode == "run":
        motion = "".join(
            f'<path d="M {x},{y} Q {x+16},{y-4} {x+34},{y}" fill="none" '
            f'stroke="{OUT}" stroke-width="2.5" stroke-linecap="round" opacity="0.45"/>'
            for x, y in [(34, 214), (28, 244), (38, 274)])
        return shadow() + motion + f'<g transform="rotate(9,160,280)">{art}</g>'
    if mode == "jump":
        return shadow(cy=420, rx=56, ry=9) + f'<g transform="translate(0,-22)">{art}</g>'
    return shadow() + art

def figure_34():
    s = shadow()
    s += legs("stand")
    s += tail()
    s += ell(166, 270, 52, 62, FUR)
    s += ell(194, 272, 23, 29, PATCH)
    s += bell()
    s += '<g transform="translate(8,0) scale(0.9)">' + ear_left() + '</g>'
    s += ear_right()
    s += horn_left() + '<g transform="translate(8,0) scale(0.9)">' + horn_right() + '</g>'
    s += '<g transform="translate(6,0)">' + ell(160, 132, 54, 53, FUR) + '</g>'
    s += '<g transform="translate(6,0)">' + ell(114, 118, 22, 20, PATCH) + '</g>'
    s += '<g transform="translate(6,0)">' + ell(160, 158, 28, 20, CREAM) + '</g>'
    s += '<g transform="translate(6,0)">' + path("M 152,150 Q 160,144 168,150 Q 160,158 152,150 Z", "#8D6E63", 'stroke-width="2.5"') + '</g>'
    s += eye(140, 122, 14, 19, ix=144, sr=4) + eye(192, 122, 16, 20, ix=196, sr=4)
    s += f'<ellipse cx="118" cy="150" rx="12" ry="8" fill="{BLUSH}" stroke="none"/>'
    s += path("M 152,166 Q 170,176 188,166", "none", 'fill="none" stroke-width="3.5"')
    return s

def figure_side():
    s = shadow()
    s += rect(128, 314, 18, 78, 9, FUR) + rect(202, 314, 18, 78, 9, FUR)
    s += rect(146, 314, 20, 80, 10, FUR) + rect(184, 314, 20, 80, 10, FUR)
    s += rect(124, 390, 26, 14, 7, HOOF) + rect(198, 390, 26, 14, 7, HOOF)
    s += rect(142, 390, 28, 15, 7, HOOF) + rect(180, 390, 28, 15, 7, HOOF)
    s += path("M 202,250 Q 226,234 234,252 Q 228,270 208,264 Z", FUR)
    s += ell(166, 270, 52, 62, FUR)
    s += ell(196, 272, 23, 29, PATCH)
    s += path("M 136,192 Q 166,208 196,192", "none", 'fill="none" stroke="#B71C1C" stroke-width="8"')
    s += ell(166, 210, 14, 15, BELL)
    s += ell(162, 204, 4, 6, "#FFFFFF", 'stroke="none" opacity="0.45"')
    # head profile facing right
    s += horn_left()
    s += path("M 100,116 C 86,112 74,126 72,150 C 70,176 76,202 88,214 "
              "C 98,202 104,182 106,160 C 108,138 112,124 122,118 Z", FUR)
    s += path("M 98,128 C 88,126 82,138 80,152 C 78,168 82,186 86,194 "
              "C 92,182 96,166 98,152 Z", INNER, 'stroke-width="2"')
    head = ("M 112,132 C 110,96 136,78 168,84 C 188,88 198,102 198,118 "
            "C 198,128 202,133 210,139 C 216,144 214,151 204,153 "
            "C 200,154 201,159 198,163 C 202,168 198,176 190,180 "
            "C 178,188 152,188 132,184 C 114,180 110,158 112,140 Z")
    s += path(head, FUR)
    s += ell(124, 116, 22, 19, PATCH)
    s += ell(178, 158, 26, 18, CREAM)
    s += path("M 196,148 Q 204,148 206,154 Q 200,158 194,154 Z", "#8D6E63", 'stroke-width="2.5"')
    s += eye(176, 120, 14, 18, ix=180, sr=4)
    s += f'<ellipse cx="138" cy="150" rx="12" ry="8" fill="{BLUSH}" stroke="none"/>'
    s += path("M 184,164 Q 194,168 200,164", "none", 'fill="none" stroke-width="3"')
    return s

def figure_back():
    s = shadow()
    s += legs("stand")
    s += tail()
    s += ell(160, 270, 56, 62, FUR)
    s += ell(186, 274, 24, 29, PATCH)
    s += bell()
    s += ear_left() + ear_right()
    s += horn_left() + horn_right()
    s += ell(160, 132, 58, 53, FUR)
    s += path("M 116,116 C 124,98 146,90 160,90 C 174,90 196,98 204,116 "
              "C 210,132 202,150 186,156 Q 160,164 134,156 "
              "C 118,150 110,132 116,116 Z", FUR)
    return s

# ---------------------------------------------------------------- ASSEMBLE
CELL_W, CELL_H = 340, 470
MARGIN, ROW_GAP = 40, 30
W = 6 * CELL_W + 2 * MARGIN
H = 2 * CELL_H + ROW_GAP + 2 * MARGIN

top = [front_figure("happy"), figure_34(), figure_side(), figure_back()]
bottom = [
    front_figure("happy", "run"),
    front_figure("happy", "jump"),
    front_figure("chewing"),
    front_figure("laughing"),
    front_figure("shocked"),
    front_figure("confused"),
]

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

out = "/data/user/0/ai.antigem/files/home/projects/BHONPU_turnaround.svg"
open(out, "w").write("\n".join(svg))
print(out)
