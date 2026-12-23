#!/usr/bin/env python3
"""Hindi-dialogue version of Episode 01 with espeak-ng voices, timed lip-sync,
original music and SFX. Renders 1920x1080 @ 24fps MP4."""
import os, sys, math, struct, wave, subprocess, re
BASE = "/data/user/0/ai.antigem/files/home/projects"
TMP = "/data/user/0/ai.antigem/files/usr/tmp/hindi_ep"
os.makedirs(TMP, exist_ok=True)
sys.path.insert(0, BASE)
import scene_anim as S
import support_cast as SC

FPS, W, H = 24, 1920, 1080

# ---- voices (espeak-ng Hindi) ---------------------------------------------
VOICES = {
    "Lallu":   dict(v="hi", p=78, s=225),
    "Pinky":   dict(v="hi", p=88, s=215),
    "Golu":    dict(v="hi", p=32, s=165),
    "Bhonpu":  dict(v="hi", p=95, s=215),
    "Halwai":  dict(v="hi", p=42, s=185),
}

# ---- script: (scene, speaker, hindi line) ---------------------------------
LINES = [
    (1, "Lallu",  "अरे मुर्गा चाचा, धीरे बोलो! मैं सपने में राजा बन रहा था!"),
    (1, "Lallu",  "पाँच मिनट और!"),
    (2, "Lallu",  "गोलू, सुबह-सुबह समोसा?"),
    (2, "Golu",   "नहीं, कल का बचा हुआ!"),
    (2, "Pinky",  "तुम्हारे पेट में घड़ी लगी है क्या?"),
    (2, "Golu",   "हाँ! भूख लगते ही अलार्म बजता है!"),
    (2, "Bhonpu", "मेंएँ! मेरे पेट में ढोल बजता है!"),
    (3, "Lallu",  "चाचा, ये लड्डू हाथी के गोले जैसा है!"),
    (3, "Halwai", "बेटा, ये खास लड्डू है। जो इसे पाए, उसकी इच्छा पूरी होती है!"),
    (3, "Pinky",  "तो क्या इसे खाया जा सकता है?"),
    (3, "Halwai", "बिल्कुल नहीं! ये सजावटी लड्डू है।"),
    (4, "Lallu",  "मैं एक रोबोट बनाऊँगा!"),
    (4, "Pinky",  "क्यों?"),
    (4, "Lallu",  "रोबोट बनकर दुकान पर जाऊँगा और चाचा से दोस्ती करूँगा!"),
    (4, "Golu",   "मैं बैटरी बनाऊँगा!"),
    (4, "Bhonpu", "मेंएँ! मैं चार्जर बनाऊँगा!"),
    (5, "Halwai", "तो गाना गाओ!"),
    (5, "Lallu",  "हमारे सिस्टम में गाना नहीं है!"),
    (5, "Bhonpu", "बैटरी लो!"),
    (5, "Pinky",  "तुम्हारे रोबोट के कान कहाँ हैं?"),
    (5, "Lallu",  "रोबोट के कान अंदर होते हैं!"),
    (5, "Halwai", "अरे! ये रोबोट नहीं, लल्लू है!"),
    (6, "Bhonpu", "मेंएँ! खुशबू तो बढ़िया है!"),
    (6, "Pinky",  "भोंपू, दूर हटो!"),
    (6, "Bhonpu", "मेंएँ! बचाओ!"),
    (7, "Pinky",  "ध्यान से!"),
    (7, "Golu",   "मैं तैयार हूँ!"),
    (7, "Golu",   "मेरा पेट गद्दा बन गया!"),
    (8, "Halwai", "जादू कुछ नहीं है। ये मेले के लिए सजावटी लड्डू था।"),
    (8, "Lallu",  "मतलब हमने बेकार में इतना हंगामा किया?"),
    (8, "Halwai", "मज़ाक ठीक है, लेकिन बिना पूछे कुछ नहीं खाना चाहिए।"),
    (9, "Golu",   "चाचा, मुझे एक और मिलेगा?"),
    (9, "Halwai", "क्यों?"),
    (9, "Golu",   "क्योंकि मेरे दो हाथ हैं!"),
    (9, "Bhonpu", "मेंएँ! मेरे तो चार पैर हैं!"),
    (9, "Lallu",  "तो मुझे आठ लड्डू चाहिए!"),
    (9, "Pinky",  "तुम्हें तो आठ दिमाग चाहिए!"),
]

# ---- generate dialogue audio ----------------------------------------------
def gen(i, speaker, text):
    cfg = VOICES[speaker]
    p = f"{TMP}/line_{i:03d}.wav"
    subprocess.run(["espeak-ng", "-v", cfg["v"], "-p", str(cfg["p"]), "-s", str(cfg["s"]),
                    "-w", p, text], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return p

def wav_info(p):
    with wave.open(p, "rb") as w:
        return w.getframerate(), w.getnchannels(), w.getsampwidth(), w.getnframes()

paths = [gen(i, sp, tx) for i, (_, sp, tx) in enumerate(LINES)]
GAP = 0.12
starts, ends = [], []
cur = 0.4
for p in paths:
    sr, ch, sw, nf = wav_info(p)
    d = nf / sr
    starts.append(cur); cur += d; ends.append(cur); cur += GAP
TOTAL = cur + 1.2

def read_wav(p):
    with wave.open(p, "rb") as w:
        return w.getframerate(), w.getnchannels(), w.getsampwidth(), w.readframes(w.getnframes())

def build_dialogue():
    sr = 22050
    total_n = int(TOTAL * sr)
    buf = [0.0] * total_n
    for i, p in enumerate(paths):
        r, ch, sw, data = read_wav(p)
        assert r == sr and ch == 1 and sw == 2
        vals = struct.unpack("<" + "h" * (len(data)//2), data)
        off = int(starts[i] * sr)
        for k, v in enumerate(vals):
            if off + k < total_n:
                buf[off+k] += v / 32767.0
    # original comedy music bed
    notes = [523,659,784,659,587,698,880,698]
    for j in range(int(TOTAL / 0.25)):
        f = notes[j % len(notes)]
        a = int(j*0.25*sr); b = min(total_n, int((j*0.25+0.22)*sr))
        for k in range(a,b):
            tt=(k-a)/sr
            env=min(1,tt/0.02)*max(0,1-tt/0.22)
            buf[k]+=0.035*math.sin(2*math.pi*f*tt)*env
    # goat bleat SFX
    for c in [6, 16, 23, 25, 35]:
        a=int(starts[c]*sr); b=min(total_n,int(ends[c]*sr))
        for k in range(a,b):
            tt=(k-a)/sr
            f=420-60*tt
            buf[k]+=0.05*math.sin(2*math.pi*f*tt)*max(0,1-tt/max(0.01,(b-a)/sr))
    peak=max(1e-6,max(abs(v) for v in buf))
    pcm=b"".join(struct.pack("<h",int(max(-1,min(1,v/peak*0.92))*32767)) for v in buf)
    out=f"{TMP}/dialogue.wav"
    with wave.open(out,"wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm)
    return out

# ---- scene visuals --------------------------------------------------------
def J(expr="happy"): return SC.jhunjhun(expr,"front")
def HW(expr="happy"): return SC.halwai(expr,"front")

def big_laddu(x,y,r):
    return (f'<g transform="translate({x},{y})"><circle r="{r}" fill="url(#jalebiG)" stroke="#C26A05" stroke-width="6"/>'
            f'<path d="M {-r*0.6},0 Q 0,{-r*0.7} {r*0.6},0 Q 0,{r*0.7} {-r*0.6},0" fill="none" stroke="#FFB433" stroke-width="8"/></g>')
def robot_box(x,y):
    return (f'<g transform="translate({x},{y})"><rect x="-90" y="-120" width="180" height="220" rx="10" fill="#C49A6C" stroke="#6E4A22" stroke-width="6"/>'
            '<rect x="-60" y="-90" width="120" height="70" rx="8" fill="#7FC7E8" stroke="#3A6D8A" stroke-width="5"/>'
            '<circle cx="-30" cy="-55" r="12" fill="#FFF"/><circle cx="30" cy="-55" r="12" fill="#FFF"/></g>')
def balloon(x,y):
    return (f'<g transform="translate({x},{y})"><ellipse cy="-70" rx="40" ry="50" fill="#FF6B6B" stroke="#B71C1C" stroke-width="4"/>'
            '<path d="M 0,-20 Q -12,20 0,60" fill="none" stroke="#B71C1C" stroke-width="3"/></g>')

def scene(n, speaker, mouth_open):
    def ex(base):
        return "laughing" if mouth_open else base
    if n == 1:
        c = ('<g transform="translate(360,760)"><rect x="-120" y="-30" width="300" height="26" rx="8" fill="#C9A46A" stroke="#7A5A34" stroke-width="5"/>'
             '<path d="M -110,-4 L -118,80 M 160,-4 L 168,80" stroke="#8B5E34" stroke-width="10"/></g>')
        c += S.place(S.LF(ex("shocked")), 900, 470, 1.0, "rotate(18,160,240)" if not mouth_open else "rotate(8,160,240)")
        return cam(1.0,960,560), c
    if n == 2:
        c = (S.place(S.LF(ex("happy")), 300, 480) + S.place(S.PF(ex("happy")), 720, 480)
             + S.place(S.GF(ex("happy")), 1140, 480) + S.place(S.BF(ex("happy")), 1560, 480, .95))
        return cam(1.3,1000,600), c
    if n == 3:
        c = big_laddu(1320,700,125)
        c += (S.place(HW(ex("happy")), 1020, 470, .95) + S.place(S.LF(ex("surprised")), 340, 480)
              + S.place(S.PF(ex("confident")), 700, 480) + S.place(S.GF(ex("shocked")), 1600, 480))
        return cam(1.25,1000,600), c
    if n == 4:
        c = ('<g transform="translate(960,780)"><rect x="-220" y="-40" width="440" height="60" rx="8" fill="#A9744F" stroke="#6E4A22" stroke-width="6"/>'
             '<rect x="-170" y="-110" width="120" height="80" fill="#C49A6C" stroke="#6E4A22" stroke-width="5"/>'
             '<rect x="60" y="-90" width="140" height="60" fill="#7FC7E8" stroke="#3A6D8A" stroke-width="5"/></g>')
        c += (S.place(S.LF(ex("happy")), 300, 480) + S.place(S.PF(ex("confused")), 700, 480)
              + S.place(S.GF(ex("happy")), 1180, 480) + S.place(S.BF(ex("laughing")), 1560, 490, .9))
        return cam(1.25,1000,600), c
    if n == 5:
        c = robot_box(940,620) + S.place(S.LF(ex("shocked")), 940, 300, .75)
        c += (S.place(HW(ex("surprised")), 1540, 470, .92) + S.place(S.PF(ex("annoyed")), 380, 480)
              + S.place(S.GF(ex("confused")), 680, 480))
        return cam(1.25,1000,600), c
    if n == 6:
        c = big_laddu(1180,760,95) + balloon(1520,380)
        c += (S.place(S.BF(ex("happy")), 1450, 480, .95) + S.place(S.PF(ex("annoyed")), 620, 480)
              + S.place(S.LF(ex("surprised")), 320, 480) + S.place(S.GF(ex("shocked")), 950, 480))
        return cam(1.25,1000,600), c
    if n == 7:
        c = ('<path d="M 760,360 Q 1120,440 1480,520" fill="none" stroke="#8B5E34" stroke-width="7"/>'
             '<ellipse cx="1480" cy="540" rx="120" ry="70" fill="none" stroke="#8B5E34" stroke-width="6"/>')
        c += (S.place(S.BF(ex("shocked"),"jump"), 1450, 250, .9) + S.place(S.PF(ex("confident")), 700, 480)
              + S.place(S.LF(ex("happy")), 320, 480) + S.place(S.GF(ex("shocked")), 1120, 480))
        return cam(1.25,1000,600), c
    if n == 8:
        c = (S.place(HW(ex("happy")), 960, 450, 1.05) + S.place(S.LF(ex("happy")), 320, 480)
             + S.place(S.PF(ex("happy")), 680, 480) + S.place(S.GF(ex("happy")), 1360, 480)
             + S.place(S.BF(ex("happy")), 1680, 490, .85))
        return cam(1.25,1000,600), c
    c = (S.place(S.LF(ex("laughing")), 300, 480) + S.place(S.PF(ex("laughing")), 700, 480)
         + S.place(S.GF(ex("laughing")), 1100, 480) + S.place(S.BF(ex("laughing")), 1500, 490, .92)
         + big_laddu(1780,820,60))
    return cam(1.25,1000,600), c

def cam(z,cx,cy):
    return f'translate({960-cx*z:.2f},{540-cy*z:.2f}) scale({z})'

def render_frame(i):
    t = i/FPS
    active = -1
    for k in range(len(LINES)):
        if starts[k] <= t < ends[k]:
            active = k; break
    if active < 0:
        # nearest scene: use scene of last finished line
        active = max(0, min(len(LINES)-1, int(t)))
    n, speaker = LINES[active][0], LINES[active][1]
    open_mouth = active >= 0 and int(t*10) % 2 == 0
    transform, actors = scene(n, speaker, open_mouth)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           + S.DEFS + SC.DEF
           + f'<g transform="{transform}">' + S.background() + actors + '</g></svg>')
    p=f"{TMP}/s_{i:05d}.svg"; q=f"{TMP}/f_{i:05d}.png"
    open(p,"w").write(svg)
    subprocess.run(["rsvg-convert","-w",str(W),"-h",str(H),p,"-o",q],check=True,
                   stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    os.remove(p)

def main():
    audio = build_dialogue()
    nf = int(TOTAL*FPS)
    print("Frames:",nf,"Duration:",round(TOTAL,2),flush=True)
    for i in range(nf):
        render_frame(i)
        if i%120==0: print(" frame",i,"/",nf,flush=True)
    out=f"{BASE}/Lallu_Ke_Lafangai_Hindi.mp4"
    subprocess.run(["ffmpeg","-y","-framerate",str(FPS),"-i",f"{TMP}/f_%05d.png",
                    "-i",audio,"-c:v","libx264","-preset","fast","-crf","20",
                    "-pix_fmt","yuv420p","-c:a","aac","-b:a","128k","-shortest",out],
                   check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    print("OUT",out,os.path.getsize(out))

if __name__=="__main__":
    main()
