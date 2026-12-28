#!/usr/bin/env python3
"""Reel de VENDA com prova social "Troca parcial x troca completa" (feed 02/01/2027 16h10), produção diária de 28/12/2026.
Parte A = trecho REAL do depoimento do cliente Ricardo (Fiat Cronos, capa de placa da Star), acervo das agências
  (_acervo/agencias/editados/depoimento_ricardo_cronos.mp4, legenda já queimada pela agência), 13,7 a 18,85 s:
  "não foi feito igual foi feito aqui hoje. Aqui foi feito completo, lá foi feito troca parcial." Faixa grafite no topo com a chamada.
Parte B = locução John Edgard 29,2 s acelerada 1,08x (2026-12/fontes/troca_parcial/) sobre b-roll: Creta de 07/12 (IMG_6884 óleo velho
  no balde, IMG_6885 Creta + máquina Motul) e brutos das agências (kit de adaptadores, visor velho x novo, mecânico no protetor).
  Trilha NOVA _codigo/audio/trilha_venda_animada.mp3 (pop-rock brasileiro, ElevenLabs, 28/12). Janeiro: sem campanha do ar, sem garantia.
Uso: python3 reel_troca_parcial_1228.py <saída.mp4>  (vídeos do Creta em /mnt/user-data/uploads/Fotos Star/)"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
import reel_lib_textoes as RL
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; A = R + "_acervo/agencias/brutos/"; E = R + "_acervo/agencias/editados/"
F = R + "2026-12/fontes/troca_parcial/"; U = "/mnt/user-data/uploads/Fotos Star/"
WD = "/home/claude/w1228/tp"; os.makedirs(WD, exist_ok=True)
OUT = os.path.abspath(sys.argv[1]); K = 1.08
GA = "&H0021C3F0&"

hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: T,Barlow Condensed ExtraBold,92,&H00FFFFFF,&H00FFFFFF,&H00090808,&H96000000,0,0,0,0,100,100,1,0,1,6,3,5,0,0,0,1
Style: Badge,Barlow Condensed ExtraBold,54,&H00FFFFFF,&H00FFFFFF,&H00090808,&H00090808,0,0,0,0,100,100,2,0,3,16,0,5,0,0,0,1
Style: Nome,Barlow Condensed ExtraBold,58,&H00111214,&H00111214,{GA},{GA},0,0,0,0,100,100,2,0,3,16,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
CL = [("ricardo", E + "depoimento_ricardo_cronos.mp4", [(13.7, 18.85)], "CLIENTE RICARDO · FIAT CRONOS")]
partes = []
for nome, src, trechos, rot in CL:
    segs = []
    for k, (s, e) in enumerate(trechos):
        p = f"{WD}/{nome}{k}.mov"; d = e - s
        RL.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s), "-t", str(d), "-i", src, "-filter_complex",
                f"[0:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},format=yuv420p,{TAG709}[v];"
                f"[0:a]afade=t=in:d=0.06,afade=t=out:st={d-0.08}:d=0.08,aresample=48000[a]",
                "-map", "[v]", "-map", "[a]", "-ac", "2", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", p])
        segs.append((p, d))
    partes.append((nome, segs, rot))
# junta os trechos da parte A e põe a faixa + textos
lst = []; ev = []; t = 0.0
for nome, segs, rot in partes:
    t0 = t
    for p, d in segs: lst.append(p); t += d
    ev.append(f"Dialogue: 2,{ts(t0)},{ts(t)},Nome,,0,0,0,,{{\\pos(540,1640)\\fad(120,0)}}{rot}")
DA = t
ev.append(f"Dialogue: 2,{ts(0)},{ts(DA)},Badge,,0,0,0,,{{\\pos(540,105)}}CLIENTE REAL DA STAR")
ev.append(f"Dialogue: 2,{ts(0)},{ts(DA)},T,,0,0,0,,{{\\pos(540,210)}}A 1ª TROCA DELE FOI")
ev.append(f"Dialogue: 2,{ts(0)},{ts(DA)},T,,0,0,0,,{{\\pos(540,305)\\c{GA}}}EM OUTRA LOJA...")
open(f"{WD}/a.ass", "w").write(hdr + "\n".join(ev) + "\n")
n = len(lst)
inp = sum([["-i", p] for p in lst], [])
RL.run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex",
        "".join(f"[{i}:v][{i}:a]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v0][a0];"
        f"[v0]drawbox=x=0:y=0:w={W}:h=380:color=0x111214@0.88:t=fill,drawbox=x=0:y=376:w={W}:h=4:color=0xF0C321@1:t=fill,"
        f"ass={WD}/a.ass,format=yuv420p,{TAG709}[v];[a0]loudnorm=I=-16:TP=-2,aresample=48000[a]",
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", f"{WD}/partA.mov"])

# ---------- parte B: locução + b-roll ----------
MUS = R + "_codigo/audio/trilha_venda_animada.mp3"
VOZ = f"{WD}/voz_rapida.wav"
RL.run(["ffmpeg", "-v", "error", "-y", "-i", F + "locucao_troca_parcial.mp3", "-af", f"atempo={K}", VOZ])
b = [x / K for x in (0, 3.10, 6.40, 9.80, 12.10, 17.15, 23.60, 27.05)]
dd = [round(b[i + 1] - b[i], 3) for i in range(len(b) - 1)]
def cl(src, ss, i, txt, max_src=None):
    s = dd[i] if max_src is None else min(dd[i], max_src)
    return dict(kind="clip", src=src, ss=ss, dur_src=s, dur=dd[i], txt=txt)
C = [
  cl(U + "IMG_6884.MOV", 3.0, 0, [("TROCA PARCIAL", "w"), ("TIRA SÓ UMA PARTE", "g")]),
  cl(U + "IMG_6884.MOV", 6.0, 1, [("O RESTO FICA LÁ,", "w"), ("MISTURADO COM O NOVO", "g")], max_src=3.0),
  cl(U + "IMG_6885.MOV", 0.0, 2, [("NA STAR A TROCA", "w"), ("É COMPLETA", "g")]),
  cl(A + "kit_adaptadores_2.mp4", 2.0, 3, [("ADAPTADOR CERTO", "w"), ("PRO SEU CÂMBIO", "g")]),
  cl(A + "visor_oleo_velho_novo.mp4", 2.6, 4, [("SAI O VELHO,", "w"), ("ENTRA O NOVO", "g")], max_src=5.5),
  cl(U + "IMG_6885.MOV", 8.5, 5, [("A PARTIR DE R$ 599,90", "w"), ("EM ATÉ 10X SEM JUROS", "g")], max_src=4.5),
  cl(A + "mecanico_protetor_carter_1.mp4", 0.5, 6, [("ORÇAMENTO EM 3 MINUTOS", "w"), ("NO WHATSAPP", "g")], max_src=3.2),
]
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 300); d = ImageDraw.Draw(c)
pill(d, W / 2, 600, "TROCA COMPLETA NA MÁQUINA", bc(48), GRAF, GOLD, padx=30, pady=12, center=True)
ctext(d, W, 690, "AQUI NA STAR", bc(116), WHITE); ctext(d, W, 810, "A GENTE RESOLVE.", bc(116), GOLD)
ctext(d, W, 960, "Troca do óleo do câmbio a partir de R$ 599,90", mr(38), WHITE)
ctext(d, W, 1010, "em até 10x sem juros", mr(38), WHITE)
ctext(d, W, 1110, "Orçamento em até 3 minutos (horário comercial)", mr(34), MUTED)
pill(d, W / 2, 1230, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1370, "Estr. dos Bandeirantes, 841", mr(34), MUTED); c.save(f"{WD}/end.png")
END = (29.3 - 27.05) / K + 1.2
res = montar(C, f"{WD}/end.png", END, "TROCA {\\c&H0021C3F0&}COMPLETA", MUS, f"{WD}/partB_v.mp4", WD, size=100)
print(res); tot = res[2]
fc = (f"[1:a]loudnorm=I=-16:TP=-2,aresample=48000,apad[v];"
      f"[2:a]atrim=0:{tot},volume=0.13,afade=t=in:d=0.3,afade=t=out:st={tot-1.2}:d=1.2[m];"
      f"[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{tot}[a]")
RL.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WD}/partB_v.mp4", "-i", VOZ, "-stream_loop", "-1", "-i", MUS,
        "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", "-t", f"{tot:.2f}", f"{WD}/partB.mov"])
RL.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WD}/partA.mov", "-i", f"{WD}/partB.mov", "-filter_complex",
        "[0:a]aresample=48000[a0];[1:a]aresample=48000[a1];"
        "[0:v][a0][1:v][a1]concat=n=2:v=1:a=1[v][ac];[ac]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]",
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", OUT])
print("ok", DA, tot)
