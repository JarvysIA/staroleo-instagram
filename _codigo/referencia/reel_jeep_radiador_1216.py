#!/usr/bin/env python3
"""Reel/anúncio Star: Fernando na Renegade, troca do trocador de calor por radiador de óleo (16/12/2026).
Fontes (Fotos Star, nunca usadas antes): IMG_3303.MOV (com a máquina Motul) e IMG_3969.MOV (Renegade verde no elevador), 4K vertical SDR.
Montagem: 3303 0,00-7,94 (gancho) + 3969 9,50-18,50 (explicação) + 3303 7,94-11,60 (chamada) + card final 3,8 s.
Os dois vídeos terminam virando para a fachada com o telefone fixo: cortado antes.
Transcrição: Whisper local (0 crédito), revisada à mão ("estar" = Star, "arrecucimento" = arrefecimento).
Uso: python3 reel_jeep_radiador_1216.py <pasta com IMG_3303.MOV e IMG_3969.MOV> <saída.mp4>"""
import subprocess, os, sys
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
from reel_lib import cor_video
from black_lib import *
SRC, OUT = sys.argv[1], os.path.abspath(sys.argv[2])
WD = os.path.dirname(OUT); os.makedirs(f"{WD}/t", exist_ok=True); os.chdir(WD)
W, H, FPS = 1080, 1920, 30
MUSIC = "/home/claude/staroleo-instagram/_codigo/audio/trilha_corporativa_m1.mp3"
GOLD_A = "&H0021C3F0&"; WHITE_A = "&H00FFFFFF&"
SEG = [("IMG_3303.MOV", 0.00, 7.94), ("IMG_3969.MOV", 9.50, 18.50), ("IMG_3303.MOV", 7.94, 11.60)]
FALA = [  # (vídeo, palavra, início, fim) no tempo do vídeo original
 ("3303", "Mais", 0.0, 1.3), ("3303", "uma", 1.3, 1.6), ("3303", "Renegade", 1.6, 2.1), ("3303", "eliminando", 2.1, 3.0),
 ("3303", "o", 3.0, 3.2), ("3303", "trocador", 3.2, 3.4), ("3303", "de", 3.4, 3.6), ("3303", "calor,", 3.6, 3.9),
 ("3303", "acabando", 3.9, 4.9), ("3303", "com", 4.9, 5.1), ("3303", "o", 5.1, 5.2), ("3303", "problema", 5.2, 5.4),
 ("3303", "da", 5.4, 5.5), ("3303", "mistura,", 5.5, 5.9), ("3303", "instalando", 5.9, 6.6), ("3303", "um", 6.6, 7.06),
 ("3303", "radiador", 7.06, 7.48), ("3303", "de", 7.48, 7.68), ("3303", "óleo.", 7.68, 7.94),
 ("3969", "Essa", 9.6, 9.84), ("3969", "substituição", 9.84, 10.52), ("3969", "é", 10.52, 10.76), ("3969", "muito", 10.76, 11.04),
 ("3969", "importante", 11.04, 11.54), ("3969", "para", 11.54, 12.06), ("3969", "que", 12.06, 12.18), ("3969", "não", 12.18, 12.3),
 ("3969", "haja", 12.3, 12.56), ("3969", "contaminação", 12.56, 13.16), ("3969", "do", 13.16, 13.4), ("3969", "seu", 13.4, 13.54),
 ("3969", "óleo", 13.54, 13.92), ("3969", "pelo", 13.92, 14.3), ("3969", "aditivo", 14.3, 14.72), ("3969", "de", 14.72, 14.8),
 ("3969", "arrefecimento.", 14.8, 15.3), ("3969", "Então", 15.8, 16.02), ("3969", "essa", 16.02, 16.18), ("3969", "substituição", 16.18, 16.86),
 ("3969", "elimina", 16.86, 17.36), ("3969", "definitivamente", 17.36, 17.98), ("3969", "o", 17.98, 18.2), ("3969", "problema.", 18.2, 18.48),
 ("3303b", "Você", 7.94, 8.58), ("3303b", "quer", 8.58, 8.8), ("3303b", "evitar", 8.8, 9.02), ("3303b", "esse", 9.02, 9.2),
 ("3303b", "problema", 9.2, 9.36), ("3303b", "no", 9.36, 9.5), ("3303b", "seu", 9.5, 9.6), ("3303b", "carro?", 9.6, 9.92),
 ("3303b", "Vem", 10.18, 10.3), ("3303b", "pra", 10.3, 10.46), ("3303b", "Star,", 10.46, 10.72), ("3303b", "vem", 10.9, 11.06),
 ("3303b", "pra", 11.06, 11.2), ("3303b", "melhor!", 11.2, 11.46)]
OFF = {"3303": -0.0, "3969": 7.94 - 9.50, "3303b": 7.94 + 9.0 - 7.94}
T_END = sum(b - a for _, a, b in SEG); END = 3.8; TOT = T_END + END

# ---------- card final (sem bairro; só WhatsApp) ----------
c = Image.new("RGB", (W, H), PRETO); d = ImageDraw.Draw(c)
pill(d, W / 2, 330, "DICA DO FERNANDO", bc(52), GRAF, GOLD, padx=30, pady=14, center=True)
y = 470
for ln, cor in (("TROCADOR DE CALOR", WHITE), ("DO JEEP?", WHITE), ("RADIADOR DE ÓLEO", GOLD), ("NA STAR.", GOLD)):
    ctext(d, W, y, ln, bc(128), cor); y += 136
y += 30
ctext(d, W, y, "RENEGADE · COMPASS · TORO", bc(64), (200, 201, 204)); y += 110
y = pill(d, W / 2, y, "WHATSAPP (21) 97544-6417", bc(62), GRAF, GOLD, padx=34, pady=18, center=True) + 26
ctext(d, W, y, "Orçamento em 3 minutos (horário comercial)", mr(40), WHITE); y += 66
ctext(d, W, y, "Estr. dos Bandeirantes, 841", mr(40), (200, 201, 204)); y += 90
ctext(d, W, y, "AQUI NA STAR A GENTE RESOLVE.", bc(60), GOLD); y += 110
logo(c, 220, (W - 220) // 2, y)
c.save("t/card.png")

parts = []
for i, (f, a, b) in enumerate(SEG):
    src = os.path.join(SRC, f); dur = b - a
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", src,
        "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},{cor_video(src)},format=yuv420p",
        "-af", f"highpass=f=90,afftdn=nf=-28,afade=t=in:d=0.04,afade=t=out:st={dur-0.06:.2f}:d=0.06,aresample=48000",
        "-ac", "2", "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-c:a", "pcm_s16le", f"t/v{i}.mov"], check=True)
    parts.append(f"t/v{i}.mov")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-i", "t/card.png", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
    "-t", str(END), "-vf", "format=yuv420p,fade=t=in:d=0.35", "-c:v", "libx264", "-crf", "14", "-c:a", "pcm_s16le", "t/end.mov"], check=True)
parts.append("t/end.mov")
open("t/list.txt", "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "t/list.txt", "-c:v", "libx264", "-crf", "14",
    "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "t/joined.mov"], check=True)

vol = f"volume='if(lt(t,{T_END}),0.13,0.45)':eval=frame"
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
Style: Cap,Barlow Condensed ExtraBold,100,&H00FFFFFF,&H00FFFFFF,&H00141211,&H96000000,0,0,0,0,100,100,1,0,1,7,3,5,40,40,0,1
Style: TagG,Barlow Condensed ExtraBold,46,&H00141211,&H00141211,&H0021C3F0,&H0021C3F0,0,0,0,0,100,100,3,0,3,14,0,5,0,0,0,1
Style: Title,Barlow Condensed ExtraBold,84,&H00FFFFFF,&H00FFFFFF,&H00141211,&H96000000,0,0,0,0,100,100,1,0,1,6,3,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
def add(st, en, style, x, y, text, layer=1, extra=""):
    ev.append(f"Dialogue: {layer},{ts(st)},{ts(en)},{style},,0,0,0,,{{\\pos({x},{y}){extra}}}{text}")
POP = "\\fscx70\\fscy70\\t(0,140,\\fscx104\\fscy104)\\t(140,220,\\fscx100\\fscy100)"
g = lambda s: "{\\c" + GOLD_A + "}" + s + "{\\c" + WHITE_A + "}"
add(0.0, 7.94, "Title", 540, 175, "TROCADOR DE CALOR DO JEEP?\\N" + g("TROQUE POR RADIADOR DE ÓLEO"), extra="\\fad(150,150)")
add(7.94, 16.94, "Title", 540, 175, "EVITA MISTURAR\\N" + g("ÁGUA COM ÓLEO"), extra="\\fad(150,150)")
add(16.94, T_END, "Title", 540, 175, "RENEGADE · COMPASS · TORO\\N" + g("TEM SOLUÇÃO NA STAR"), extra="\\fad(150,150)")
add(0.0, T_END, "TagG", 540, 320, "DICA DO FERNANDO", extra="\\fad(150,150)")
words = [(t, a + OFF[v], b + OFF[v]) for v, t, a, b in FALA]
groups, cur = [], []
for w in words:
    cur.append(w)
    if w[0][-1] in ".,!?" or len(cur) == 3 or len(" ".join(x[0] for x in cur)) > 16: groups.append(cur); cur = []
if cur: groups.append(cur)
clean = lambda s: s.upper().rstrip(".,!?")
for gi, grp in enumerate(groups):
    nxt = groups[gi + 1][0][1] if gi + 1 < len(groups) else T_END
    for k, w in enumerate(grp):
        st = w[1]; en = grp[k + 1][1] if k + 1 < len(grp) else min(grp[-1][2] + 0.45, nxt - 0.01, T_END)
        txt = " ".join((g(clean(x[0])) if j == k else clean(x[0])) for j, x in enumerate(grp))
        add(st, en, "Cap", 540, 1400, txt, layer=2, extra=POP if k == 0 else "")
open("t/subs.ass", "w").write(hdr + "\n".join(ev) + "\n")

gimg = Image.new("RGBA", (W, H), (0, 0, 0, 0)); px = gimg.load()
for yy in range(H):
    a = int(200 * (1 - yy / 330) ** 1.3) if yy < 330 else (int(150 * min(1, (yy - 1250) / 600)) if yy > 1250 else 0)
    for x in range(W): px[x, yy] = (17, 18, 20, a)
gimg.save("t/grad.png")
fc = (f"movie=t/grad.png[gr];[0:v][gr]overlay=0:0:enable='lt(t,{T_END})'[v0];"
      "[v0]ass=t/subs.ass,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709[v]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "t/joined.mov", "-i", "t/mix.wav", "-filter_complex", fc, "-map", "[v]", "-map", "1:a",
    "-t", f"{TOT:.2f}", "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
print("ok", round(T_END, 2), round(TOT, 2))
