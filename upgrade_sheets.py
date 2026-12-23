import os
BASE = "/data/user/0/ai.antigem/files/home/projects/"

def transform(src, dst, reps):
    s = open(BASE + src).read()
    for old, new in reps:
        if old not in s:
            raise SystemExit("MISSING in %s: %r" % (src, old[:90]))
        s = s.replace(old, new, 1)
    open(BASE + dst, "w").write(s)
    print("wrote", dst)

LALLU_OLD = '''SKIN   = "#C88451"
HAIR   = "#1A1410"
WHITE  = "#FFFFFF"
IRIS   = "#4A2511"
PUPIL  = "#140B06"
SHIRT  = "#FFD400"
SHIRTD = "#E0B400"
SHORTS = "#1E88E5"
SHORTD = "#1565C0"
SHOE   = "#E53935"
OUT    = "#1A1A1A"
MOUTH  = "#6E2B2B"
TONGUE = "#EF6A7A"
BLUSH  = "#E57373"
SWEAT  = "#81D4FA"
SW = 3.6
'''

LALLU_NEW = '''SKIN   = "url(#skinG)"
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
'''

lallu_reps = [
    (LALLU_OLD, LALLU_NEW),
    ('    s += rect(202, 182, 30, 32, 12, SHIRT)\n',
     '    s += rect(202, 182, 30, 32, 12, SHIRT)\n'
     '    s += \'<ellipse cx="132" cy="210" rx="16" ry="24" fill="#FFFFFF" stroke="none" opacity="0.12"/>\'\n'),
    ('    s += rect(162, 280, 50, 58, 14, SHORTS)\n',
     '    s += rect(162, 280, 50, 58, 14, SHORTS)\n'
     '    s += \'<ellipse cx="126" cy="298" rx="9" ry="16" fill="#FFFFFF" stroke="none" opacity="0.13"/>\'\n'
     '    s += \'<ellipse cx="180" cy="298" rx="9" ry="16" fill="#FFFFFF" stroke="none" opacity="0.13"/>\'\n'),
    ('    s += rect(164, 408, 48, 9, 4, WHITE)\n',
     '    s += rect(164, 408, 48, 9, 4, WHITE)\n'
     '    s += \'<ellipse cx="124" cy="394" rx="11" ry="5" fill="#FFFFFF" stroke="none" opacity="0.28"/>\'\n'
     '    s += \'<ellipse cx="180" cy="394" rx="11" ry="5" fill="#FFFFFF" stroke="none" opacity="0.28"/>\'\n'),
    ('    s += line(124, 397, 138, 397, WHITE, 3)\n    s += line(180, 397, 194, 397, WHITE, 3)\n',
     '    s += line(124, 397, 138, 397, "#FFFFFF", 3)\n    s += line(180, 397, 194, 397, "#FFFFFF", 3)\n'),
    ('    s += ell(160, 116, 66, 65, SKIN)\n',
     '    s += ell(160, 116, 66, 65, SKIN)\n'
     '    s += \'<ellipse cx="134" cy="98" rx="30" ry="20" fill="#FFFFFF" stroke="none" opacity="0.11"/>\'\n'),
    ('    s += path(HAIR_FRONT, HAIR)\n',
     '    s += path(HAIR_FRONT, HAIR)\n'
     '    s += path("M 114,76 Q 138,58 162,60", "none", \'fill="none" stroke="#6A4A38" stroke-width="3" stroke-linecap="round" opacity="0.55"\')\n'
     '    s += path("M 178,64 Q 198,72 208,88", "none", \'fill="none" stroke="#6A4A38" stroke-width="2.5" stroke-linecap="round" opacity="0.45"\')\n'),
    ('def figure_34():\n    s = ""', 'def figure_34():\n    s = SHADOW'),
    ('def figure_side():\n    s = ""', 'def figure_side():\n    s = SHADOW'),
    ('def figure_back():\n    s = body_front(back=True)', 'def figure_back():\n    s = SHADOW + body_front(back=True)'),
    ('    return body_front() + head_front(expr)', '    return SHADOW + body_front() + head_front(expr)'),
    ('       f\'<rect width="{W}" height="{H}" fill="#FFFFFF"/>\',',
     '       DEF,\n       f\'<rect width="{W}" height="{H}" fill="#FFFFFF"/>\','),
    ('LALLU_turnaround.svg', 'LALLU_turnaround_painterly.svg'),
]
transform("lallu_sheet.py", "lallu_sheet_v2.py", lallu_reps)

PINKY_OLD = '''SKIN    = "#C8895F"
SKIN_D  = "#A96B45"
HAIR    = "#17110E"
WHITE   = "#FFFFFF"
IRIS    = "#4A2511"
PUPIL   = "#140B06"
FROCK   = "#F368A6"
FROCK_D = "#D44E88"
RIBBON  = "#9B59B6"
RIBBON_D= "#7D3C98"
OUT     = "#1A1A1A"
MOUTH   = "#6E2B2B"
TONGUE  = "#EF6A7A"
BLUSH   = "#E57373"
SW = 3.6
'''

PINKY_NEW = '''SKIN    = "url(#skinG)"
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
'''

pinky_reps = [
    (PINKY_OLD, PINKY_NEW),
    ('    s += path(frock, FROCK)\n',
     '    s += path(frock, FROCK)\n'
     '    s += \'<ellipse cx="134" cy="212" rx="18" ry="26" fill="#FFFFFF" stroke="none" opacity="0.13"/>\'\n'
     '    s += \'<ellipse cx="196" cy="268" rx="10" ry="30" fill="#FFFFFF" stroke="none" opacity="0.07"/>\'\n'),
    ('    s += ell(160, 116, 64, 63, SKIN)\n',
     '    s += ell(160, 116, 64, 63, SKIN)\n'
     '    s += \'<ellipse cx="134" cy="98" rx="28" ry="19" fill="#FFFFFF" stroke="none" opacity="0.11"/>\'\n'),
    ('    s += path(HAIR_FRONT if bangs else HAIR_FRONT, HAIR)\n',
     '    s += path(HAIR_FRONT if bangs else HAIR_FRONT, HAIR)\n'
     '    s += path("M 116,74 Q 138,58 160,60", "none", \'fill="none" stroke="#6A4A38" stroke-width="3" stroke-linecap="round" opacity="0.5"\')\n'
     '    s += path("M 180,64 Q 198,72 208,88", "none", \'fill="none" stroke="#6A4A38" stroke-width="2.5" stroke-linecap="round" opacity="0.4"\')\n'),
    ('def front_figure(expr="happy", pose="normal"):\n    return body(pose) + pony_left() + pony_right() + head_front(expr)',
     'def front_figure(expr="happy", pose="normal"):\n    return SHADOW + body(pose) + pony_left() + pony_right() + head_front(expr)'),
    ('def figure_34():\n    s = body()', 'def figure_34():\n    s = SHADOW + body()'),
    ('def figure_side():\n    s = ""', 'def figure_side():\n    s = SHADOW'),
    ('def figure_back():\n    s = body(back=True)', 'def figure_back():\n    s = SHADOW + body(back=True)'),
    ('       f\'<rect width="{W}" height="{H}" fill="#FFFFFF"/>\',',
     '       DEF,\n       f\'<rect width="{W}" height="{H}" fill="#FFFFFF"/>\','),
    ('PINKY_turnaround.svg', 'PINKY_turnaround_painterly.svg'),
]
transform("pinky_sheet.py", "pinky_sheet_v2.py", pinky_reps)
