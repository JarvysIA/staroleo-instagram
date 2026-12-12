#!/usr/bin/env python3
"""Reel de venda "Quanto custa trocar o óleo do câmbio automático?" (feed de sexta 18/12/2026 16h10, dia PAR do teste).
Feito em 11/12 na nuvem SEM o notebook: só closes do repositório (nenhum carro identificável):
cortes do reel do VW (reel_cortes_cambio_tokyo_sem_audio, sem texto até 11,6 s), faixa do meio dos reels da Renegade
(funil e visor) e do Cronos (cárter), máquina Höche com os Mobil (reel_e_hoje_black_friday 18 s, sem o selo) e o
Fernando com os sprays (reel_ar_gratis_dezembro 5,3 s). Locução John Edgard (flow KJuBwi0GwYx4qvBllemi, 26,6 s, 221
créditos; 2026-12/fontes/quanto_custa/locucao_quanto_custa.mp3), textões no tempo das palavras, trilha corporativa_m1."""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; WD = "/home/claude/w1112/qc"; os.makedirs(WD, exist_ok=True)
VW = R + "2026-11/lote-2026-11-27/reel_cortes_cambio_tokyo_sem_audio.mp4"
AR = R + "2026-12/lote-2026-12-05/reel_ar_gratis_dezembro.mp4"
REN = R + "2026-10/lote-2026-10-28/reel_renegade_preventiva.mp4"
CRO = R + "2026-10/lote-2026-10-23/reel_cronos_ramone_v2.mp4"
HOJE = R + "2026-11/lote-2026-11-20/reel_e_hoje_black_friday.mp4"
q = lambda v, t, n: quadro(v, t, f"{WD}/{n}.jpg")
fx = lambda v, t, n, a=0.28, b=0.68, top=380: faixa_sobre_fundo(q(v, t, n), a, b, f"{WD}/{n}_f.jpg", top=top)
# tempos das frases (palavras da locução): 0 | 3.04 | 4.56 | 7.0 | 9.44 | 13.7 | 16.46 | 18.55 | 20.77 | 24.55 | fim 26.7
C = [
  dict(kind="foto", png=q(VW, 4.6, "dreno"), dur=3.04, txt=[("QUANTO CUSTA TROCAR", "w"), ("O ÓLEO DO CÂMBIO?", "g")]),
  dict(kind="foto", png=q(VW, 5.6, "borra"), dur=1.52, z=(1.1, 1.0), txt=[("DEPENDE DO", "w"), ("SEU CARRO.", "g")]),
  dict(kind="foto", png=q(VW, 6.0, "motul"), dur=2.44, txt=[("CADA CÂMBIO PEDE", "w"), ("UM ÓLEO ESPECÍFICO", "g")]),
  dict(kind="foto", png=fx(REN, 33.5, "funil"), dur=2.44, z=(1.08, 1.0), txt=[("E A QUANTIDADE", "w"), ("MUDA DE CARRO PRA CARRO", "g")]),
  dict(kind="foto", png=fx(HOJE, 18.0, "maq", 0.21, 0.62, 330), dur=4.26, txt=[("O ORÇAMENTO SAI", "w"), ("PELO MODELO DO CARRO", "g")]),
  dict(kind="foto", png=q(VW, 7.0, "filtros"), dur=2.76, z=(1.08, 1.0), txt=[("MANDA O MODELO", "w"), ("NO WHATSAPP", "g"), ("E RECEBE O VALOR", "r")]),
  dict(kind="foto", png=fx(REN, 35.0, "visor"), dur=2.09, txt=[("TROCA COMPLETA", "w"), ("NA MÁQUINA", "g")]),
  dict(kind="foto", png=q(VW, 9.2, "maqvw"), dur=2.22, z=(1.08, 1.0), txt=[("EM ATÉ 10X", "w"), ("SEM JUROS", "g")]),
  dict(kind="foto", png=faixa_sobre_fundo(q(AR, 5.3, "ar"), 0.335, 0.70, f"{WD}/fern.jpg", top=380), dur=3.78, z=(1.0, 1.06),
       txt=[("EM DEZEMBRO:", "w"), ("HIGIENIZAÇÃO DO AR", "g"), ("100% GRÁTIS", "r")]),
  dict(kind="foto", png=fx(CRO, 9.0, "carter"), dur=2.4, z=(1.08, 1.0), txt=[("AQUI NA STAR", "w"), ("A GENTE RESOLVE.", "g")]),
]
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 330); d = ImageDraw.Draw(c)
ctext(d, W, 700, "MANDA O MODELO,", bc(120), WHITE); ctext(d, W, 830, "RECEBE O VALOR.", bc(120), GOLD)
ctext(d, W, 1020, "Troca completa do óleo do câmbio automático", mr(38), (225, 226, 228))
ctext(d, W, 1075, "Dezembro: higienização do ar grátis (até 31/12)", mr(38), (225, 226, 228))
pill(d, W / 2, 1180, "EM ATÉ 10X SEM JUROS", bc(64), WHITE, (40, 41, 44), padx=36, pady=16, center=True)
pill(d, W / 2, 1330, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1470, "Estr. dos Bandeirantes, 841", mr(36), MUTED); c.save(f"{WD}/end.png")
OUT = R + "2026-12/lote-2026-12-11/reel_quanto_custa.mp4"; os.makedirs(os.path.dirname(OUT), exist_ok=True)
print(montar(C, f"{WD}/end.png", 3.3, "ORÇAMENTO PELO {\\c&H0021C3F0&}WHATSAPP", R + "_codigo/audio/trilha_corporativa_m1.mp3",
             OUT, WD, voz=R + "2026-12/fontes/quanto_custa/locucao_quanto_custa.mp3", voz_delay=0.0))
