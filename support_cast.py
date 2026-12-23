#!/usr/bin/env python3
# Master Jhunjhun & Halwai Chacha — painterly 2D model sheets matching the cast.
import re

OUT = "#241610"
SKIN = "url(#skinG)"
HAIR = "url(#hairG)"
WHITE = "url(#whiteG)"
IRIS = "url(#irisG)"
PUPIL = "#140B06"
KURTA = "url(#kurtaG)"
DHOTI = "url(#dhotiG)"
APRON = "url(#apronG)"
WOOD = "url(#woodG)"
BLUSH = "url(#blushG)"
MOUTH = "#6E2B2B"
SW = 3.4

DEF = """<defs>
<linearGradient id="skinG" x1="0" y1="0" x2="0.85" y2="1">
<stop offset="0%" stop-color="#EFC49B"/><stop offset="55%" stop-color="#C98F63"/><stop offset="100%" stop-color="#A9714A"/>
</linearGradient>
<linearGradient id="hairG" x1="0" y1="0" x2="0.7" y2="1">
<stop offset="0%" stop-color="#9E9E9E"/><stop offset="100%" stop-color="#4A4A4A"/>
</linearGradient>
<linearGradient id="whiteG" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#FFFFFF"/><stop offset="100%" stop-color="#DFE7EB"/>
</linearGradient>
<radialGradient id="irisG" cx="35%" cy="28%" r="72%">
<stop offset="0%" stop-color="#8C5226"/><stop offset="100%" stop-color="#321906"/>
</radialGradient>
<linearGradient id="kurtaG" x1="0" y1="0" x2="0.8" y2="1">
<stop offset="0%" stop-color="#FFFDF4"/><stop offset="55%" stop-color="#F3EAD4"/><stop offset="100%" stop-color="#D8C9A6"/>
</linearGradient>
<linearGradient id="dhotiG" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#FFFFFF"/><stop offset="100%" stop-color="#E2E6E8"/>
</linearGradient>
<linearGradient id="apronG" x1="0" y1="0" x2="0.7" y2="1">
<stop offset="0%" stop-color="#A9744F"/><stop offset="100%" stop-color="#6D4529"/>
</linearGradient>
<linearGradient id="woodG" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#A87B4F"/><stop offset="100%" stop-color="#5D3A1A"/>
</linearGradient>
<radialGradient id="blushG" cx="50%" cy="50%" r="50%">
<stop offset="0%" stop-color="#E57373" stop-opacity="0.55"/><stop offset="100%" stop-color="#E57373" stop-opacity="0"/>
</radialGradient>
<radialGradient id="shadowG" cx="50%" cy="50%" r="50%">
<stop offset="0%" stop-color="#000000" stop-opacity="0.28"/><stop offset="100%" stop-color="#000000" stop-opacity="0"/>
</radialGradient>
</defs>"""

SHADOW = '<ellipse cx="160" cy="434" rx="72" ry="12" fill="url(#shadowG)" stroke="none"/>'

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
def line(x1,y1,x2,y2,c=OUT,w=3,extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>'

def eyes(cx1, cx2, cy, rx, ry, expr, glasses=False):
    s = ""
    for cx in (cx1, cx2):
        s += ell(cx, cy, rx, ry, WHITE)
        s += ell(cx, cy+2, rx*0.5, ry*0.55, IRIS)
        s += ell(cx, cy+2, rx*0.26, ry*0.32, PUPIL)
        s += f'<circle cx="{cx-rx*0.3}" cy="{cy-ry*0.3}" r="3.5" fill="#FFFFFF" stroke="none"/>'
    if expr == "laughing":
        s = path(f"M {cx1-rx},{cy+2} Q {cx1},{cy-10} {cx1+rx},{cy+2}", "none", 'fill="none" stroke-width="3.5"')
        s += path(f"M {cx2-rx},{cy+2} Q {cx2},{cy-10} {cx2+rx},{cy+2}", "none", 'fill="none" stroke-width="3.5"')
    if glasses:
        s += f'<circle cx="{cx1}" cy="{cy}" r="{rx+5}" fill="none" stroke="#3A3A3A" stroke-width="3.5"/>'
        s += f'<circle cx="{cx2}" cy="{cy}" r="{rx+5}" fill="none" stroke="#3A3A3A" stroke-width="3.5"/>'
        s += line(cx1+rx+5, cy, cx2-rx-5, cy, "#3A3A3A", 3.5)
    return s

def mouth(expr):
    if expr == "laughing":
        return path("M 138,168 Q 160,204 182,168 Z", MOUTH) + ell(160,180,8,5,"#F48FB1",'stroke="none"')
    if expr == "surprised":
        return ell(160,172,9,12,MOUTH)
    if expr == "stern" or expr == "angry":
        return path("M 142,176 Q 160,164 178,176", "none", 'fill="none" stroke-width="4"')
    if expr == "confused":
        return path("M 148,174 Q 154,166 160,174 Q 166,182 172,172", "none", 'fill="none" stroke-width="3.5"')
    if expr == "dramatic":
        return ell(160,174,11,15,MOUTH)
    return path("M 144,170 Q 160,182 176,170", "none", 'fill="none" stroke-width="3.5"')

# ---------------------------------------------------------------- MASTER JHUNJHUN
def jhunjhun_body():
    s = ""
    s += rect(98, 208, 20, 68, 10, SKIN) + ell(108,278,13,13,SKIN)
    s += rect(222, 208, 20, 68, 10, SKIN) + ell(232,278,13,13,SKIN)
    s += rect(147,166,26,24,8,SKIN)
    s += path("M 124,182 Q 160,196 196,182 L 204,300 Q 160,312 116,300 Z", KURTA)
    s += path("M 144,183 L 160,196 L 176,183", "none", 'fill="none" stroke="#C9B78E" stroke-width="3"')
    s += ell(112,190,16,14,KURTA) + ell(208,190,16,14,KURTA)
    s += line(160,202,160,294,"#C9B78E",2.5,'opacity="0.8"')
    for y in (216,238,260,282):
        s += ell(160,y,3,3,"#B9A87E",'stroke-width="1.5"')
    # dhoti
    s += path("M 118,300 Q 160,310 202,300 L 210,378 Q 160,390 110,378 Z", DHOTI)
    s += path("M 128,306 Q 120,340 118,376", "none", 'fill="none" stroke="#C9CFD2" stroke-width="2.5"')
    s += path("M 192,306 Q 200,340 202,376", "none", 'fill="none" stroke="#C9CFD2" stroke-width="2.5"')
    # sandals
    s += rect(116,384,44,22,10,"#8D6E63") + rect(160,384,44,22,10,"#8D6E63")
    # wooden stick in right hand
    s += rect(244,222,11,172,5,WOOD)
    s += ell(249,280,12,12,SKIN)
    return s

def jhunjhun_head(expr="happy"):
    s = ""
    s += ell(96,126,11,15,SKIN) + ell(224,126,11,15,SKIN)
    s += ell(160,120,60,62,SKIN)
    # side grey hair
    s += path("M 104,104 Q 96,124 104,148 Q 112,140 114,116 Z", HAIR)
    s += path("M 216,104 Q 224,124 216,148 Q 208,140 206,116 Z", HAIR)
    # bald shine
    s += '<ellipse cx="160" cy="86" rx="30" ry="14" fill="#FFFFFF" stroke="none" opacity="0.18"/>'
    # brows
    if expr in ("stern","angry"):
        s += line(112,104,150,114,OUT,6) + line(170,114,208,104,OUT,6)
    elif expr == "confused":
        s += path("M 112,100 Q 130,90 150,102", "none", 'fill="none" stroke-width="5"')
        s += line(170,108,206,102,OUT,5)
    else:
        s += path("M 114,104 Q 132,96 150,104", "none", 'fill="none" stroke-width="5"')
        s += path("M 170,104 Q 188,96 206,104", "none", 'fill="none" stroke-width="5"')
    s += eyes(132,188,124,15,19,expr,glasses=True)
    # big black-and-white moustache
    s += path("M 160,148 Q 138,140 116,152 Q 126,166 142,160 Q 152,158 160,152 Z", "#2B2B2B")
    s += path("M 160,148 Q 182,140 204,152 Q 194,166 178,160 Q 168,158 160,152 Z", "#2B2B2B")
    s += path("M 130,150 Q 142,150 150,152", "none", 'fill="none" stroke="#EFEFEF" stroke-width="3.5"')
    s += path("M 190,150 Q 178,150 170,152", "none", 'fill="none" stroke="#EFEFEF" stroke-width="3.5"')
    s += ell(160,146,5,5,SKIN)
    s += f'<ellipse cx="112" cy="152" rx="11" ry="7" fill="{BLUSH}" stroke="none"/>'
    s += f'<ellipse cx="208" cy="152" rx="11" ry="7" fill="{BLUSH}" stroke="none"/>'
    s += mouth(expr)
    return s

def jhunjhun(expr="happy", view="front"):
    s = SHADOW + jhunjhun_body()
    if view == "front":
        return s + jhunjhun_head(expr)
    if view == "34":
        s += '<g transform="translate(6,0)">' + jhunjhun_head(expr) + '</g>'
        return s
    if view == "side":
        s += path("M 112,122 C 110,84 140,66 172,74 C 190,78 198,92 198,110 "
                  "C 198,120 202,126 210,132 C 216,137 214,144 206,146 "
                  "C 202,148 203,153 200,158 C 194,170 176,178 154,178 "
                  "C 130,178 112,154 112,136 Z", SKIN)
        s += path("M 106,108 Q 98,128 106,150 Q 114,142 116,118 Z", HAIR)
        s += path("M 162,148 Q 184,142 202,152 Q 192,164 176,158 Z", "#2B2B2B")
        s += eyes(180,180,124,13,17,expr,glasses=True)
        s += mouth(expr)
        return s
    # back
    s += path("M 104,120 Q 102,72 160,68 Q 218,72 216,120 Q 210,150 190,156 "
              "Q 160,166 130,156 Q 110,150 104,120 Z", HAIR)
    return s

# ---------------------------------------------------------------- HALWAI CHACHA
def halwai_body(apron_on=True):
    s = ""
    s += rect(96,208,20,68,10,SKIN) + ell(106,278,13,13,SKIN)
    s += rect(224,208,20,68,10,SKIN) + ell(234,278,13,13,SKIN)
    s += rect(147,166,26,24,8,SKIN)
    s += path("M 124,182 Q 160,196 196,182 L 204,300 Q 160,312 116,300 Z", KURTA)
    s += path("M 144,183 L 160,196 L 176,183", "none", 'fill="none" stroke="#C9B78E" stroke-width="3"')
    s += ell(112,190,16,14,KURTA) + ell(208,190,16,14,KURTA)
    if apron_on:
        s += path("M 136,206 L 184,206 Q 196,252 196,300 Q 160,310 124,300 Q 124,252 136,206 Z", APRON)
        s += path("M 136,206 Q 160,216 184,206", "none", 'fill="none" stroke="#5D3A1A" stroke-width="3"')
        s += line(136,218,136,296,"#8B5E34",2.5)
        s += line(184,218,184,296,"#8B5E34",2.5)
        # ladle in left hand
        s += line(104,278,86,214,WOOD,6)
        s += ell(86,210,11,14,WOOD)
    # dhoti
    s += path("M 118,300 Q 160,310 202,300 L 210,378 Q 160,390 110,378 Z", DHOTI)
    s += path("M 128,306 Q 120,340 118,376", "none", 'fill="none" stroke="#C9CFD2" stroke-width="2.5"')
    s += path("M 192,306 Q 200,340 202,376", "none", 'fill="none" stroke="#C9CFD2" stroke-width="2.5"')
    s += rect(116,384,44,22,10,"#8D6E63") + rect(160,384,44,22,10,"#8D6E63")
    return s

def halwai_head(expr="happy"):
    s = ""
    s += ell(96,126,11,15,SKIN) + ell(224,126,11,15,SKIN)
    s += ell(160,120,60,62,SKIN)
    # short black hair with grey temples
    s += path("M 102,112 C 100,68 126,50 160,50 C 194,50 220,68 218,112 "
              "C 206,96 196,90 186,90 Q 174,100 160,90 Q 146,100 134,90 "
              "C 124,92 112,100 102,112 Z", HAIR)
    s += path("M 106,108 Q 102,124 108,138 Q 114,128 114,112 Z", "#9E9E9E")
    s += path("M 214,108 Q 218,124 212,138 Q 206,128 206,112 Z", "#9E9E9E")
    if expr in ("stern","angry"):
        s += line(112,104,150,114,OUT,5) + line(170,114,208,104,OUT,5)
    elif expr == "confused":
        s += path("M 112,100 Q 130,90 150,102", "none", 'fill="none" stroke-width="4.5"')
        s += line(170,108,206,102,OUT,4.5)
    else:
        s += path("M 114,104 Q 132,94 150,104", "none", 'fill="none" stroke-width="4.5"')
        s += path("M 170,104 Q 188,94 206,104", "none", 'fill="none" stroke-width="4.5"')
    s += eyes(132,188,124,15,19,expr)
    # small grey moustache
    s += path("M 160,148 Q 140,142 122,152 Q 134,162 148,156 Q 154,153 160,150 Z", "#8E8E8E")
    s += path("M 160,148 Q 180,142 198,152 Q 186,162 172,156 Q 166,153 160,150 Z", "#8E8E8E")
    s += ell(160,146,5,5,SKIN)
    s += f'<ellipse cx="112" cy="152" rx="11" ry="7" fill="{BLUSH}" stroke="none"/>'
    s += f'<ellipse cx="208" cy="152" rx="11" ry="7" fill="{BLUSH}" stroke="none"/>'
    s += mouth(expr)
    return s

def halwai(expr="happy", view="front"):
    s = SHADOW + halwai_body()
    if view == "front":
        return s + halwai_head(expr)
    if view == "34":
        return s + '<g transform="translate(6,0)">' + halwai_head(expr) + '</g>'
    if view == "side":
        s += path("M 112,122 C 110,84 140,66 172,74 C 190,78 198,92 198,110 "
                  "C 198,120 202,126 210,132 C 216,137 214,144 206,146 "
                  "C 202,148 203,153 200,158 C 194,170 176,178 154,178 "
                  "C 130,178 112,154 112,136 Z", SKIN)
        s += path("M 106,106 Q 102,124 108,140 Q 116,130 116,112 Z", "#9E9E9E")
        s += path("M 162,148 Q 182,142 200,152 Q 188,162 172,156 Z", "#8E8E8E")
        s += eyes(180,180,124,13,17,expr)
        s += mouth(expr)
        return s
    return s + path("M 104,116 Q 102,70 160,68 Q 218,70 216,116 Q 208,148 184,152 "
                    "Q 160,160 136,152 Q 112,148 104,116 Z", HAIR)

# ---------------------------------------------------------------- ASSEMBLE
CELL_W, CELL_H = 340, 470
MARGIN, ROW_GAP = 40, 30

def sheet(top, bottom, path_out, cols):
    items = [top, bottom]
    W = cols * CELL_W + 2 * MARGIN
    H = 2 * CELL_H + ROW_GAP + 2 * MARGIN
    gap = (W - 2 * MARGIN - len(top) * CELL_W) / (len(top) + 1)
    def row(row_items):
        return "".join(f'<g transform="translate({MARGIN+gap+i*(CELL_W+gap):.1f},0)">{a}</g>'
                       for i, a in enumerate(row_items))
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           DEF, f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
           f'<g transform="translate(0,{MARGIN})">' + row(items[0]) + '</g>',
           f'<g transform="translate(0,{MARGIN+CELL_H+ROW_GAP})">' + row(items[1]) + '</g>',
           '</svg>']
    open(path_out, "w").write("\n".join(svg))
    print(path_out)

sheet([jhunjhun("happy","front"), jhunjhun("stern","34"), jhunjhun("happy","side"), jhunjhun("happy","back")],
      [jhunjhun("laughing"), jhunjhun("surprised"), jhunjhun("confused"), jhunjhun("dramatic")],
      "/data/user/0/ai.antigem/files/home/projects/Master_Jhunjhun_turnaround.svg", 4)

sheet([halwai("happy","front"), halwai("happy","34"), halwai("happy","side"), halwai("happy","back")],
      [halwai("laughing"), halwai("surprised"), halwai("confused"), halwai("stern")],
      "/data/user/0/ai.antigem/files/home/projects/Halwai_Chacha_turnaround.svg", 4)
