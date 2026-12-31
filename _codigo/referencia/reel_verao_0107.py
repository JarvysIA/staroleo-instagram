#!/usr/bin/env python3
"""Reel INFORMATIVO "Verão no Rio: o calor também pesa no câmbio" (feed 07/01/2027 16h10), produção diária de 31/12/2026.
Locução John Edgard 25,2 s, "[serious, confident, steady pace]", 1 take, acelerada 1,08x (2026-12/fontes/verao_0107/
locucao_verao.mp3, palavras em words_verao.json; flow Ny5cFjDjtzyQpe7aQ4A8). Cenas: foto de IA do trânsito no verão do Rio
(seedream-5-lite, ia_verao.png), visor da máquina Motul do vídeo IMG_6927 do notebook (08/12; só o visor, sem o carro),
filtro velho x novo (WhatsApp 16/12), foto de IA da mão na alavanca (2026-12/fontes/habitos_avisos/ia_alavanca.png) e a
máquina Höche da foto IMG_2699 (só a máquina). Trilha NOVA trilha_verao_bossa (bossa nova instrumental, ElevenLabs 31/12;
o reel anterior, 06/01, usa a trilha_divertida). Janeiro: sem campanha, sem garantia.
Uso: python3 reel_verao_0107.py <saída.mp4>"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
import reel_lib_textoes as RL
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"
F = R + "2026-12/fontes/verao_0107/"; HA = R + "2026-12/fontes/habitos_avisos/"
WD = "/home/claude/w1231/rv"; os.makedirs(WD, exist_ok=True)
OUT = os.path.abspath(sys.argv[1]); K = 1.08
MUS = R + "_codigo/audio/trilha_verao_bossa.mp3"
VOZ = f"{WD}/voz_rapida.wav"
RL.run(["ffmpeg", "-v", "error", "-y", "-i", F + "locucao_verao.mp3", "-af", f"atempo={K}", VOZ])
b = [x / K for x in (0, 4.00, 6.32, 9.60, 12.40, 16.72, 21.04, 23.04)]
dd = [round(b[i + 1] - b[i], 3) for i in range(len(b) - 1)]
def cl(src, ss, i, txt, max_src=None):
    s = dd[i] if max_src is None else min(dd[i], max_src)
    return dict(kind="clip", src=src, ss=ss, dur_src=s, dur=dd[i], txt=txt)
def ft(png, i, txt, z=(1.0, 1.12)):
    return dict(kind="foto", png=png, dur=dd[i], z=z, txt=txt)
C = [
  ft(F + "ia_verao.png", 0, [("VERÃO NO RIO:", "w"), ("CALOR + TRÂNSITO", "g"), ("PARADO", "g")], z=(1.0, 1.10)),
  cl(F + "visor_6927_a.mp4", 0.0, 1, [("E O SEU CÂMBIO", "w"), ("SENTE", "g")]),
  cl(F + "visor_6927_b.mp4", 0.0, 2, [("NO CALOR, O ÓLEO", "w"), ("TRABALHA", "w"), ("MAIS QUENTE", "g")]),
  ft(F + "filtro_velho_novo_1612.jpg", 3, [("ÓLEO VELHO", "r"), ("JÁ NÃO PROTEGE", "w"), ("COMO DEVERIA", "g")]),
  ft(HA + "ia_alavanca.png", 4, [("TRANCO", "r"), ("DEMORA PRA ENGATAR", "w"), ("DESGASTE", "g")], z=(1.05, 1.15)),
  ft(F + "vw_maquina.jpg", 5, [("VAI VIAJAR NAS FÉRIAS?", "w"), ("AVALIAÇÃO DO", "w"), ("ÓLEO DO CÂMBIO", "g")]),
  cl(F + "visor_6927_c.mp4", 0.0, 6, [("AQUI NA STAR", "w"), ("É GRÁTIS", "g")]),
]
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 260); d = ImageDraw.Draw(c)
ctext(d, W, 540, "SEU CÂMBIO JÁ DEU", bc(90), WHITE); ctext(d, W, 640, "SINAL NESTE CALOR?", bc(90), GOLD)
ctext(d, W, 820, "AQUI NA STAR", bc(100), WHITE); ctext(d, W, 925, "A GENTE RESOLVE.", bc(100), GOLD)
ctext(d, W, 1070, "Avaliação do óleo do câmbio grátis", mr(38), WHITE)
ctext(d, W, 1120, "Em até 10x sem juros", mr(34), MUTED)
pill(d, W / 2, 1240, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1380, "Estr. dos Bandeirantes, 841", mr(34), MUTED); c.save(f"{WD}/end.png")
END = (25.23 - 23.04) / K + 1.4
res = montar(C, f"{WD}/end.png", END, "DICA DA {\\c&H0021C3F0&}STAR", MUS, f"{WD}/v.mp4", WD, size=96)
tot = res[2]
fc = (f"[1:a]loudnorm=I=-16:TP=-2,aresample=48000,apad[v];"
      f"[2:a]atrim=0:{tot},volume=0.13,afade=t=in:d=0.3,afade=t=out:st={tot-1.2}:d=1.2[m];"
      f"[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{tot},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
RL.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WD}/v.mp4", "-i", VOZ, "-stream_loop", "-1", "-i", MUS,
        "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", "-t", f"{tot:.2f}", OUT])
print("ok", res)
