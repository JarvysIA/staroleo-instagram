#!/usr/bin/env python3
"""Reel informativo 'Trocou só o óleo? E o filtro?' (feed de terça 08/12/2026 16h10, dia PAR do teste).
Montagem de closes do acervo nunca usados (filtro e tampa do câmbio velho x novo) + BMW X2 no elevador com a máquina,
locução John Edgard (1 take, 404 créditos, flow AH16zwxw5IdWzmTwzQbu; arquivo em 2026-12/fontes/filtro_cambio/),
textões por frase (tempos pelo silencedetect), trilha corporativa_m1 e card final 'Aqui na Star a gente resolve.'
+ 10x sem juros + WhatsApp + endereço sem o bairro. Sem Black."""
import subprocess, os, sys
W, H, FPS = 1080, 1920, 30
WD = "/home/claude/w0112"; os.makedirs(WD + "/t", exist_ok=True); os.chdir(WD)
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
from black_lib import *
from star_lib import abrir, grade
from PIL import Image, ImageDraw
T = "/mnt/user-data/uploads/Fotos Star/Anúncio Star/Tudo até Outubro 26/"
N = "/mnt/user-data/uploads/Fotos Star/Anúncio Star/Novembro 26/"
MUSIC = "/home/claude/staroleo-instagram/_codigo/audio/trilha_corporativa_m1.mp3"
VOZ = "/home/claude/staroleo-instagram/2026-12/fontes/filtro_cambio/locucao_filtro.mp3"
OUT = "/home/claude/staroleo-instagram/2026-12/lote-2026-12-01/reel_filtro_do_cambio.mp4"
TAG709 = "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv"
def run(a): subprocess.run(a, check=True)
def enc(out): return ["-an", "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", out]

def card(src, name, fy=0.5, fx=0.5, box=None):
    im = grade(abrir(src).convert("RGB"))
    if box: w, h = im.size; im = im.crop((int(box[0]*w), int(box[1]*h), int(box[2]*w), int(box[3]*h)))
    p = f"t/{name}.png"; cover(im, W, H, fy=fy, fx=fx).save(p); return p

def foto(png, d, out, z0=1.0, z1=1.12, cx=0.5, cy=0.5):
    n = int(round(d * FPS))
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-vf",
         f"scale={W*2}:{H*2},zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw*{cx}-iw/zoom/2':y='ih*{cy}-ih/zoom/2':d={n}:s={W}x{H}:fps={FPS},format=yuv420p,{TAG709}",
         "-frames:v", str(n)] + enc(out))

VO = 0.3
X2 = N + "IMG_6508.HEIC"
SC = [  # (png, dur, textos, zoom)  — cortes nos começos de frase da locução (+0.3 s)
  (card(T + "IMG_4438.HEIC", "a"), 3.25, [("TROCOU SÓ O ÓLEO?", "w"), ("E O FILTRO?", "g")], (1.0, 1.10)),
  (card(T + "IMG_1937.HEIC", "b"), 1.94, [("OLHA O QUE", "w"), ("SAI LÁ DE DENTRO", "g")], (1.10, 1.0)),
  (card(T + "IMG_4282.HEIC", "c"), 2.44, [("O FILTRO SEGURA", "w"), ("A SUJEIRA", "g")], (1.0, 1.10)),
  (card(T + "IMG_4121.HEIC", "d"), 1.83, [("COM O TEMPO,", "w"), ("ELE ENTOPE", "g")], (1.08, 1.0)),
  (card(T + "IMG_2698.HEIC", "e"), 3.74, [("ÓLEO NOVO +", "w"), ("FILTRO VELHO =", "w"), ("JÁ COMEÇA SUJO", "g")], (1.0, 1.10)),
  (card(T + "IMG_3067.HEIC", "f"), 2.47, [("POR ISSO, AQUI", "w"), ("A TROCA É COMPLETA", "g")], (1.10, 1.0)),
  (card(T + "IMG_1849.HEIC", "g"), 2.1, [("O CÁRTER DESCE", "w"), ("O FILTRO É TROCADO", "g")], (1.0, 1.08)),
  (card(X2, "h", fy=0.9, box=(0.1, 0.5, 0.75, 1.0)), 2.46, [("ÓLEO NOVO", "w"), ("NA MÁQUINA", "g")], (1.0, 1.10)),
  (card(X2, "i", fy=0.3, box=(0, 0.02, 1, 0.62)), 2.17, [("MANDA O MODELO", "w"), ("NO WHATSAPP", "g")], (1.08, 1.0)),
  (card(T + "IMG_5988.HEIC", "j"), 2.2, [("AQUI NA STAR", "w"), ("A GENTE RESOLVE.", "g")], (1.0, 1.08)),
]
parts, starts, t = [], [], 0.0
for i, (png, d, txt, z) in enumerate(SC):
    p = f"t/s{i}.mp4"; foto(png, d, p, z0=z[0], z1=z[1], cy=0.47)
    parts.append(p); starts.append(t); t += d
V_END = t; END = 3.3; TOT = V_END + END

c = Image.new("RGB", (W, H), PRETO); logo(c, 240, (W - 240) // 2, 330)
d = ImageDraw.Draw(c)
ctext(d, W, 720, "AQUI NA STAR", bc(130), WHITE); ctext(d, W, 860, "A GENTE RESOLVE.", bc(130), GOLD)
ctext(d, W, 1060, "Troca completa do óleo do câmbio automático", mr(38), (225, 226, 228))
ctext(d, W, 1120, "óleo novo + filtro novo, na máquina", mr(38), (225, 226, 228))
pill(d, W / 2, 1230, "EM ATÉ 10X SEM JUROS", bc(64), WHITE, (40, 41, 44), padx=36, pady=16, center=True)
pill(d, W / 2, 1380, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1520, "Estr. dos Bandeirantes, 841", mr(36), MUTED); c.save("t/end.png")
run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", "t/end.png", "-t", str(END), "-vf", f"fps={FPS},format=yuv420p,{TAG709}"] + enc("t/end.mp4"))
parts.append("t/end.mp4")
open("t/list.txt", "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "t/list.txt", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "t/joined.mp4"])

run(["ffmpeg", "-v", "error", "-y", "-i", VOZ, "-af", "loudnorm=I=-16:TP=-2,aresample=48000", "-ac", "2", "t/voz.wav"])
VEND = VO + 24.1
vol = f"volume='if(lt(t,{VEND}),0.16,0.40)':eval=frame"
fc = (f"[0:a]adelay={int(VO*1000)}:all=1[v];[1:a]atrim=0:{TOT},{vol},afade=t=in:d=0.2,afade=t=out:st={TOT-1.0}:d=1.0[m];"
      f"[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{TOT},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
run(["ffmpeg", "-v", "error", "-y", "-i", "t/voz.wav", "-stream_loop", "-1", "-i", MUSIC, "-filter_complex", fc, "-map", "[a]", "-ar", "48000", "t/mix.wav"])

GA = "&H0021C3F0&"
def ts(x): x = max(x, 0); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: W,Barlow Condensed ExtraBold,118,&H00FFFFFF,&H00FFFFFF,&H00090808,&H96000000,0,0,0,0,100,100,1,0,1,8,5,5,0,0,0,1
Style: G,Barlow Condensed ExtraBold,118,{GA},{GA},&H00090808,&H96000000,0,0,0,0,100,100,1,0,1,8,5,5,0,0,0,1
Style: Badge,Barlow Condensed ExtraBold,60,&H00FFFFFF,&H00FFFFFF,&H00090808,&H00090808,0,0,0,0,100,100,2,0,3,18,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
POP = "\\fad(80,100)\\fscx60\\fscy60\\t(0,160,\\fscx106\\fscy106)\\t(160,240,\\fscx100\\fscy100)"
ev = []
for i, (png, d, txt, z) in enumerate(SC):
    a = starts[i]; b = starts[i + 1] if i + 1 < len(SC) else V_END
    n = len(txt); y0 = 1400 - (n - 1) * 66
    for j, (ln, col) in enumerate(txt):
        st = a + 0.05 + j * 0.22
        ev.append(f"Dialogue: 1,{ts(st)},{ts(b - 0.03)},{'G' if col == 'g' else 'W'},,0,0,0,,{{\\pos(540,{y0 + j*132}){POP}}}{ln}")
ev.append(f"Dialogue: 2,{ts(0)},{ts(V_END)},Badge,,0,0,0,,{{\\pos(540,300)\\fad(200,0)}}FILTRO DO {{\\c{GA}}}CÂMBIO")
open("t/subs.ass", "w").write(hdr + "\n".join(ev) + "\n")

run(["ffmpeg", "-y", "-v", "error", "-i", "t/joined.mp4", "-i", "t/mix.wav", "-filter_complex",
     f"[0:v]ass=t/subs.ass,{TAG709}[v]",
     "-map", "[v]", "-map", "1:a", "-t", f"{TOT:.2f}", "-c:v", "libx264", "-preset", "slow", "-crf", "16",
     "-profile:v", "high", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", OUT])
print("ok", [round(s, 2) for s in starts], round(V_END, 2), round(TOT, 2))
