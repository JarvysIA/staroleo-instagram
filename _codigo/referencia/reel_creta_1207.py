#!/usr/bin/env python3
"""Reel 'Já passou aqui · Hyundai Creta' (material enviado pelo Fernando no chat em 07/12/2026 às 23h33): Creta nova geração
prata no elevador, capa de placa da Star. IMG_6884.MOV (12,3 s: mão no bujão, óleo velho escorrendo no balde com borra,
Creta no elevador) + IMG_6885.MOV (13,1 s: Creta + máquina Motul, visor, máquina inteira) + foto do Creta com a máquina e
9 Mobil ATF (2026-12/fontes/creta_1207/foto_creta_maquina_mobil.jpg). Vídeos HLG do iPhone com cor_video. Textões por
cena, trilha r15mil, card final da campanha de dezembro (ar-condicionado grátis). Sem locução, 0 crédito.
Uso: python3 reel_creta_1207.py <IMG_6884.mov> <IMG_6885.mov> <saída.mp4>"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
import reel_lib_textoes as RL
from reel_lib_textoes import *
from reel_lib import cor_video
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; WD = "/home/claude/w1207/creta"; os.makedirs(WD, exist_ok=True)
V84, V85, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), os.path.abspath(sys.argv[3])
FOTO = R + "2026-12/fontes/creta_1207/foto_creta_maquina_mobil.jpg"

def clipe_cor(src, ss, dur_src, dur, out):
    f = dur / dur_src
    RL.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur_src), "-i", src, "-vf",
            f"setpts={f}*PTS,fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},{cor_video(src)},format=yuv420p",
            "-t", str(dur)] + enc(out))
RL.clipe = clipe_cor
C = [
  dict(kind="clip", src=V84, ss=6.0, dur_src=2.0, dur=2.3, txt=[("OLHA O QUE SAIU", "w"), ("DESSE CÂMBIO", "g")]),
  dict(kind="clip", src=V84, ss=0.4, dur_src=1.8, dur=1.8, txt=[("HYUNDAI CRETA", "w"), ("NA STAR", "g")]),
  dict(kind="clip", src=V84, ss=3.4, dur_src=1.8, dur=1.9, txt=[("ÓLEO VELHO", "w"), ("PRA FORA", "g")]),
  dict(kind="clip", src=V85, ss=0.2, dur_src=1.8, dur=1.8, txt=[("TROCA COMPLETA", "w"), ("NA MÁQUINA", "g")]),
  dict(kind="clip", src=V85, ss=8.1, dur_src=1.6, dur=1.7, txt=[("EQUIPAMENTO", "w"), ("ESPECIALIZADO", "g")]),
  dict(kind="foto", png=FOTO, dur=2.0, z=(1.0, 1.08), txt=[("ÓLEO CERTO", "w"), ("PRO SEU CÂMBIO", "g")]),
  dict(kind="clip", src=V85, ss=10.8, dur_src=1.8, dur=1.9, txt=[("AGORA É O SEU.", "w"), ("CHAMA A STAR.", "g")]),
]
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 300); d = ImageDraw.Draw(c)
pill(d, W / 2, 600, "CAMPANHA DE DEZEMBRO", bc(46), GRAF, GOLD, padx=30, pady=12, center=True)
ctext(d, W, 700, "TROCOU O ÓLEO", bc(120), WHITE); ctext(d, W, 825, "DO CÂMBIO?", bc(120), WHITE)
d.rounded_rectangle((90, 965, W - 90, 1185), radius=14, outline=GOLD, width=5)
ctext(d, W, 985, "GANHA A HIGIENIZAÇÃO", bc(82), GOLD); ctext(d, W, 1075, "DO AR-CONDICIONADO", bc(82), GOLD)
pill(d, W / 2, 1215, "100% GRÁTIS", bc(52), WHITE, (229, 57, 53), padx=30, pady=12, center=True)
ctext(d, W, 1320, "Até 31/12, na troca do óleo do câmbio automático.", mr(34), (225, 226, 228))
ctext(d, W, 1368, "Em até 10x sem juros.", mr(34), (225, 226, 228))
ctext(d, W, 1450, "AQUI NA STAR A GENTE RESOLVE.", bc(64), WHITE)
pill(d, W / 2, 1550, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1690, "Estr. dos Bandeirantes, 841", mr(34), MUTED); c.save(f"{WD}/end.png")
print(montar(C, f"{WD}/end.png", 3.3, "JÁ PASSOU AQUI · {\\c&H0021C3F0&}HYUNDAI CRETA", R + "_codigo/audio/trilha_r15mil.mp3", OUT, WD))
