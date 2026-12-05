#!/usr/bin/env python3
"""Reel Star (campanha de DEZEMBRO/2026): todo cliente que trocar o óleo do câmbio automático em dezembro ganha a
higienização do ar-condicionado 100% grátis. Fernando no balcão, na frente da prateleira de óleos, com os 2 sprays na mão
(IMG_5282.MOV, enviado no chat em 05/12, 13 s, vertical HLG 60 fps, microfone de lapela). Fala (Scribe):
"Campanha de Black Friday fez tanto sucesso que durante o mês de dezembro, todo cliente que trocar o óleo de câmbio vai
ganhar uma limpeza de ar-condicionado totalmente grátis. Entre em contato com a gente agora mesmo e agende a sua troca de óleo"
Usado 0,70 a 12,70 s (vídeo inteiro). Chamada fixa no topo, legenda palavra por palavra, card final com WhatsApp.
Uso: python3 reel_ar_gratis_dezembro.py <vídeo IMG_5282.mov> <pasta de trabalho> <saída.mp4>"""
import json, subprocess, os, sys
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
from reel_lib import cor_video
from star_lib import *
SRC, WD, OUT = os.path.abspath(sys.argv[1]), sys.argv[2], os.path.abspath(sys.argv[3])
os.makedirs(WD, exist_ok=True); os.chdir(WD); os.makedirs("t", exist_ok=True)
WORDS = "/home/claude/staroleo-instagram/2026-12/fontes/ac_gratis/words_scribe.json"
W, H, FPS = 1080, 1920, 30
MUSIC = "/home/claude/staroleo-instagram/_codigo/audio/trilha_corporativa_m1.mp3"
GOLD_A = "&H0021C3F0&"; WHITE_A = "&H00FFFFFF&"
A, B = 0.70, 12.70
END = 3.8
PRETO = (8, 8, 9)

# ---------- chamada fixa no topo (abaixo dos 250 px da interface) ----------
top = Image.new("RGBA", (W, H), (0, 0, 0, 0)); px = top.load()
for yy in range(0, 700):
    a = 215 if yy < 560 else int(215 * (700 - yy) / 140)
    for x in range(W): px[x, yy] = (17, 18, 20, a)
d = ImageDraw.Draw(top)
y = pill(d, W / 2, 268, "SÓ EM DEZEMBRO", bc(44), GRAF, GOLD, padx=26, pady=10, center=True) + 18
f = bc(92); L1, L2 = "TROCOU O ÓLEO DO CÂMBIO,", "GANHA A HIGIENIZAÇÃO DO AR"
while max(d.textlength(L1, font=f), d.textlength(L2, font=f)) > W - 90: f = bc(f.size - 2)
ctext(d, W, y, L1, f, WHITE); y += f.size + 4
ctext(d, W, y, L2, f, GOLD); y += f.size + 22
pill(d, W / 2, y, "100% GRÁTIS", bc(54), WHITE, (229, 57, 53), padx=30, pady=10, center=True)
top.save("t/top.png")

# ---------- card final ----------
c = Image.new("RGB", (W, H), PRETO); logo(c, 210, (W - 210) // 2, 270)
d = ImageDraw.Draw(c); y = 560
y = pill(d, W / 2, y, "CAMPANHA DE DEZEMBRO", bc(46), GRAF, GOLD, padx=28, pady=10, center=True) + 40
ctext(d, W, y, "TROCOU O ÓLEO", bc(130), WHITE); y += 138
ctext(d, W, y, "DO CÂMBIO?", bc(130), WHITE); y += 170
S1, S2 = "GANHA A HIGIENIZAÇÃO", "DO AR-CONDICIONADO"
f1 = bc(96); h = 2 * f1.size + 150
d.rounded_rectangle((60, y, W - 60, y + h), radius=20, fill=PRETO, outline=GOLD, width=6)
ctext(d, W, y + 26, S1, f1, GOLD); ctext(d, W, y + 30 + f1.size, S2, f1, GOLD)
pill(d, W / 2, y + 2 * f1.size + 52, "100% GRÁTIS", bc(54), WHITE, (229, 57, 53), padx=30, pady=8, center=True)
y += h + 34
ctext(d, W, y, "Até 31/12, na troca do óleo do câmbio automático.", mr(34), (225, 226, 228)); y += 52
ctext(d, W, y, "Em até 10x sem juros.", mr(34), (225, 226, 228)); y += 84
ctext(d, W, y, "AQUI NA STAR A GENTE RESOLVE.", bc(64), WHITE); y += 96
pill(d, W / 2, y, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, y + 128, "Estr. dos Bandeirantes, 841", mr(34), MUTED)
c.save("t/card.png")

# ---------- vídeo ----------
dur = B - A
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(A), "-to", str(B), "-i", SRC,
    "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},{cor_video(SRC)},format=yuv420p",
    "-af", f"highpass=f=90,afade=t=in:d=0.05,afade=t=out:st={dur-0.08:.2f}:d=0.08,aresample=48000",
    "-ac", "2", "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-c:a", "pcm_s16le", "t/v0.mov"], check=True)
words = [(w["text"], w["start"] - A, w["end"] - A) for w in json.load(open(WORDS)) if A - 0.05 <= w["start"] < B]
T_END = dur; TOT = T_END + END
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-i", "t/card.png", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
    "-t", str(END), "-vf", "format=yuv420p,fade=t=in:d=0.35", "-c:v", "libx264", "-crf", "14", "-c:a", "pcm_s16le", "t/end.mov"], check=True)
open("t/list.txt", "w").write(f"file '{os.path.abspath('t/v0.mov')}'\nfile '{os.path.abspath('t/end.mov')}'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "t/list.txt", "-c:v", "libx264", "-crf", "14",
    "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "t/joined.mov"], check=True)

vol = f"volume='if(lt(t,{T_END}),0.07,0.45)':eval=frame"
fc = (f"[0:a]loudnorm=I=-16:TP=-2,aresample=48000[s];[1:a]atrim=0:{TOT},{vol},afade=t=in:d=0.4,afade=t=out:st={TOT-1.0}:d=1.0[m];"
      f"[s][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{TOT},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "t/joined.mov", "-stream_loop", "-1", "-i", MUSIC, "-filter_complex", fc,
    "-map", "[a]", "-ar", "48000", "t/mix.wav"], check=True)

def ts(x): x = max(x, 0); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Barlow Condensed ExtraBold,104,&H00FFFFFF,&H00FFFFFF,&H00141211,&H96000000,0,0,0,0,100,100,1,0,1,7,3,5,40,40,0,1
Style: TagB,Barlow Condensed ExtraBold,40,&H0021C3F0,&H0021C3F0,&H00141211,&H00141211,0,0,0,0,100,100,3,0,3,12,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
def add(st, en, style, x, y, text, layer=1, extra=""):
    ev.append(f"Dialogue: {layer},{ts(st)},{ts(en)},{style},,0,0,0,,{{\\pos({x},{y}){extra}}}{text}")
POP = "\\fscx70\\fscy70\\t(0,140,\\fscx104\\fscy104)\\t(140,220,\\fscx100\\fscy100)"
g = lambda s: "{\\c" + GOLD_A + "}" + s + "{\\c" + WHITE_A + "}"
add(0.0, T_END, "TagB", 540, 1560, "ATÉ 31/12 ★ NA TROCA DO ÓLEO DO CÂMBIO", extra="\\fad(150,150)")
groups, cur = [], []
for w in words:
    cur.append(w)
    if w[0][-1] in ".,!?" or len(cur) == 3 or len(" ".join(x[0] for x in cur)) > 16: groups.append(cur); cur = []
if cur: groups.append(cur)
clean = lambda s: s.upper().rstrip(".,!") if not s.endswith("?") else s.upper()
for gi, grp in enumerate(groups):
    nxt = groups[gi + 1][0][1] if gi + 1 < len(groups) else T_END
    for k, w in enumerate(grp):
        st = w[1]; en = grp[k + 1][1] if k + 1 < len(grp) else min(grp[-1][2] + 0.45, nxt - 0.01, T_END)
        txt = " ".join((g(clean(x[0])) if j == k else clean(x[0])) for j, x in enumerate(grp))
        add(st, en, "Cap", 540, 1410, txt, layer=2, extra=POP if k == 0 else "")
open("t/subs.ass", "w").write(hdr + "\n".join(ev) + "\n")

gimg = Image.new("RGBA", (W, H), (0, 0, 0, 0)); px = gimg.load()
for yy in range(H):
    a = int(170 * min(1, (yy - 1100) / 500)) if yy > 1100 else 0
    for x in range(W): px[x, yy] = (17, 18, 20, a)
gimg.save("t/grad.png")
fc = (f"movie=t/grad.png[gr];movie=t/top.png[tp];[0:v][gr]overlay=0:0:enable='lt(t,{T_END})'[v0];"
      f"[v0][tp]overlay=0:0:enable='lt(t,{T_END})'[v1];"
      "[v1]ass=t/subs.ass,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709[v]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "t/joined.mov", "-i", "t/mix.wav", "-filter_complex", fc, "-map", "[v]", "-map", "1:a",
    "-t", f"{TOT:.2f}", "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
print("ok", round(T_END, 2), round(TOT, 2))
