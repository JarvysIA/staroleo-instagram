#!/usr/bin/env python3
"""VW "Olha o que saiu desse câmbio" SEM Black November (21/12/2026).
O anúncio "VW dezembro" (120249348782620265) usava o vídeo de novembro com selo BLACK NOVEMBER, "até 30% de desconto",
"cobrimos ofertas" e card final Black (Fernando viu o story patrocinado em 21/12). Fontes de 05/11 perdidas:
- cabeça = reel_cambio_vw_black_voz.mp4 de 0 a 15,45 s (até "patinando?"), selo coberto por "CÂMBIO AUTOMÁTICO · 10X SEM JUROS";
- rabo = locução do R$ 599,90 (mesma voz John Edgard): "Troca de óleo do câmbio automático a partir de 599,90 em até 10x sem juros"
  + "Aqui na Star a gente resolve", cenas do acervo das agências, card final do R$ 599,90; trilha corporativa_m1 continuando."""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; A = R + "_acervo/agencias/brutos/"; WD = "/home/claude/vwfix/w"; os.makedirs(WD, exist_ok=True)
OLD = R + "2026-11/lote-2026-11-05/reel_cambio_vw_black_voz.mp4"; CUT = 15.45
VOZ = R + "2026-12/fontes/preco_599/locucao_preco_599.mp3"
OUT = R + "2026-12/lote-2026-12-21/reel_vw_cambio_sem_black.mp4"
def run(a): subprocess.run(a, check=True)
T709 = "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv"
BADGE = "CÂMBIO AUTOMÁTICO · {\\c&H0021C3F0&}10X SEM JUROS"
# 1) cabeça: corta e cobre o selo
open(f"{WD}/badge.ass", "w").write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Badge,Barlow Condensed ExtraBold,64,&H00FFFFFF,&H00FFFFFF,&H00090808,&H00090808,0,0,0,0,100,100,2,0,3,22,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 5,0:00:00.00,0:00:30.00,Badge,,0,0,0,,{{\\pos(540,300)}}{BADGE}
""")
run(["ffmpeg", "-v", "error", "-y", "-i", OLD, "-t", str(CUT), "-filter_complex", f"[0:v]ass={WD}/badge.ass,{T709}[v];[0:a]afade=t=out:st={CUT-0.08}:d=0.08[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", f"{WD}/head.mov"])
# 2) voz do rabo: 0–7,62 + 0,10 s de pausa + 16,25–fim
run(["ffmpeg", "-v", "error", "-y", "-i", VOZ, "-filter_complex",
     "[0:a]atrim=0:7.62,asetpts=PTS-STARTPTS,apad=pad_dur=0.10[a];[0:a]atrim=start=16.25,asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1[o]",
     "-map", "[o]", f"{WD}/voz_rabo.wav"])
# trilha continuando de onde a cabeça parou
run(["ffmpeg", "-v", "error", "-y", "-ss", str(CUT), "-i", R + "_codigo/audio/trilha_corporativa_m1.mp3", "-t", "40", f"{WD}/trilha_cont.wav"])
def cl(n, ss, dur, txt): return dict(kind="clip", src=A + n + ".mp4", ss=ss, dur_src=dur, dur=dur, txt=txt)
C = [
  cl("visor_oleo_velho_novo", 0.3, 1.72, [("TROCA DE ÓLEO DO", "w"), ("CÂMBIO AUTOMÁTICO", "g")]),
  cl("maquina_hoche_nova_2", 0.0, 3.80, [("A PARTIR DE", "w"), ("R$ 599,90", "g")]),
  cl("kit_adaptadores_1", 0.5, 2.20, [("EM ATÉ 10X", "w"), ("SEM JUROS", "g")]),
  cl("maquina_hoche_nova_1", 0.0, 2.20, [("AQUI NA STAR", "w"), ("A GENTE RESOLVE.", "g")]),
]
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 300); d = ImageDraw.Draw(c)
ctext(d, W, 640, "TROCA DE ÓLEO DO", bc(96), WHITE); ctext(d, W, 745, "CÂMBIO AUTOMÁTICO", bc(96), WHITE)
ctext(d, W, 860, "A PARTIR DE", bc(70), (225, 226, 228)); ctext(d, W, 935, "R$ 599,90", bc(170), GOLD)
pill(d, W / 2, 1180, "EM ATÉ 10X SEM JUROS", bc(64), WHITE, (40, 41, 44), padx=36, pady=16, center=True)
pill(d, W / 2, 1330, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1460, "Respondemos em até 3 minutos (horário comercial)", mr(36), (225, 226, 228))
ctext(d, W, 1520, "Estr. dos Bandeirantes, 841", mr(36), MUTED); c.save(f"{WD}/end.png")
print(montar(C, f"{WD}/end.png", 3.4, BADGE, f"{WD}/trilha_cont.wav", f"{WD}/tail.mp4", f"{WD}/t", voz=f"{WD}/voz_rabo.wav", voz_delay=0.0))
# 3) junta
run(["ffmpeg", "-v", "error", "-y", "-i", f"{WD}/head.mov", "-i", f"{WD}/tail.mp4", "-filter_complex",
     f"[0:v][1:v]concat=n=2:v=1:a=0,{T709}[v];[1:a]afade=t=in:d=0.06[ta];[0:a][ta]concat=n=2:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high", "-pix_fmt", "yuv420p",
     "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", OUT])
print("ok", OUT)
