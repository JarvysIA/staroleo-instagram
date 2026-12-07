#!/usr/bin/env python3
"""Reel de venda 'Só em dezembro: trocou o óleo do câmbio, ganha a higienização do ar' (feed de sexta 11/12/2026 07h10).
Feito em 06/12 sem o notebook: faixa do meio (sem legenda nem selo) dos reels já publicados do Creta, da Renegade e
do Cronos, sobre o próprio vídeo desfocado; Fernando com os sprays (quadro do reel_ar_gratis_dezembro);
textões por cena, trilha r15mil, card final da campanha. Sem locução, 0 crédito."""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
import reel_lib_textoes as RL
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; WD = "/home/claude/w0612/argratis"; os.makedirs(WD, exist_ok=True)
CR = R + "2026-10/lote-2026-10-26/reel_creta_tampa_frontal.mp4"
RE = R + "2026-10/lote-2026-10-28/reel_renegade_preventiva.mp4"
CRO = R + "2026-10/lote-2026-10-23/reel_cronos_ramone_v2.mp4"
AR = R + "2026-12/lote-2026-12-05/reel_ar_gratis_dezembro.mp4"
Y0, Y1, TOP = 0.28, 0.68, 380

def clipe_band(src, ss, dur_src, dur, out):
    f = dur / dur_src
    RL.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur_src), "-i", src, "-filter_complex",
            f"[0:v]setpts={f}*PTS,fps={FPS},scale={W}:{H},split[a][b];[a]crop={W}:{int(H*(Y1-Y0))}:0:{int(H*Y0)}[band];"
            f"[b]boxblur=30:2,eq=brightness=-0.22[bg];[bg][band]overlay=0:{TOP},format=yuv420p,{TAG709}[v]",
            "-map", "[v]", "-t", str(dur)] + enc(out))
RL.clipe = lambda src, ss, dur_src, dur, out: clipe_band(src, ss, dur_src, dur, out)
fern = faixa_sobre_fundo(quadro(AR, 5.3, f"{WD}/ar.jpg"), 0.335, 0.70, f"{WD}/fern.jpg", top=TOP)
C = [
  dict(kind="clip", src=CR, ss=18.2, dur_src=1.8, dur=2.0, txt=[("TROCOU O ÓLEO", "w"), ("DO CÂMBIO?", "g")]),
  dict(kind="clip", src=RE, ss=34.0, dur_src=1.8, dur=1.8, txt=[("SÓ EM DEZEMBRO,", "w"), ("VOCÊ GANHA", "g")]),
  dict(kind="foto", png=fern, dur=2.6, z=(1.0, 1.05), txt=[("HIGIENIZAÇÃO DO", "w"), ("AR-CONDICIONADO", "g"), ("100% GRÁTIS", "r")]),
  dict(kind="clip", src=CRO, ss=10.0, dur_src=1.8, dur=1.8, txt=[("ÓLEO CERTO", "w"), ("PRO SEU CÂMBIO", "g")]),
  dict(kind="clip", src=CRO, ss=0.1, dur_src=1.7, dur=1.8, txt=[("FILTRO NOVO NO", "w"), ("LUGAR DO VELHO", "g")]),
  dict(kind="clip", src=RE, ss=32.0, dur_src=1.8, dur=1.8, txt=[("TROCA COMPLETA", "w"), ("NA MÁQUINA", "g")]),
  dict(kind="clip", src=CR, ss=26.0, dur_src=2.0, dur=2.0, txt=[("ATÉ 31/12", "w"), ("EM ATÉ 10X SEM JUROS", "g")]),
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
print(montar(C, f"{WD}/end.png", 3.3, "SÓ EM {\\c&H0021C3F0&}DEZEMBRO", R + "_codigo/audio/trilha_r15mil.mp3",
             R + "2026-12/lote-2026-12-06/reel_ar_gratis_cortes.mp4", WD))
