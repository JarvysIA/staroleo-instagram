#!/usr/bin/env python3
"""Reel informativo 'Vai pegar a estrada no fim de ano?' (feed de quinta 10/12/2026 16h10, dia PAR do teste).
Feito em 06/12 sem o notebook: cortes do reel do VW (reel_cortes_cambio_tokyo_sem_audio, sem texto até 11,6 s),
fotos de 2026-10/fontes/, Fernando com os sprays (quadro do reel_ar_gratis_dezembro). Textões no ritmo da locução
John Edgard gerada (flow 6ojd21X4LXLN9NZN9o8Z, 27,5 s, 453 créditos). O download do áudio foi barrado nesta sessão,
então a versão publicada vai SÓ com trilha (corporativa_m1). Se o áudio for baixado depois para
2026-12/fontes/estrada/locucao_estrada.mp3, rode com o argumento 'voz' para a versão com locução."""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; WD = "/home/claude/w0612/estrada"; os.makedirs(WD, exist_ok=True)
VW = R + "2026-11/lote-2026-11-27/reel_cortes_cambio_tokyo_sem_audio.mp4"
AR = R + "2026-12/lote-2026-12-05/reel_ar_gratis_dezembro.mp4"
F = R + "2026-10/fontes/"
q = lambda v, t, n: quadro(v, t, f"{WD}/{n}.jpg")
fern = faixa_sobre_fundo(q(AR, 5.3, "ar"), 0.335, 0.70, f"{WD}/fern.jpg", top=380)
C = [
  dict(kind="clip", src=VW, ss=9.8, dur_src=1.85, dur=2.16, txt=[("VAI PEGAR A ESTRADA", "w"), ("NO FIM DE ANO?", "g")]),
  dict(kind="clip", src=VW, ss=0.0, dur_src=2.08, dur=2.08, txt=[("OLHA O CÂMBIO", "w"), ("AUTOMÁTICO ANTES", "g")]),
  dict(kind="foto", png=q(VW, 4.6, "dreno"), dur=1.52, txt=[("TRANCO NA", "w"), ("TROCA DE MARCHA?", "g")]),
  dict(kind="foto", png=q(VW, 3.0, "carter"), dur=1.44, z=(1.1, 1.0), txt=[("DEMORA PRA", "w"), ("ENGATAR?", "g")]),
  dict(kind="foto", png=q(VW, 7.5, "balde"), dur=1.04, txt=[("CHEIRO DE", "w"), ("QUEIMADO?", "g")]),
  dict(kind="foto", png=q(VW, 5.6, "borra"), dur=2.24, z=(1.1, 1.0), txt=[("PODE SER", "w"), ("ÓLEO VELHO", "g")]),
  dict(kind="foto", png=F + "cronos/foto_cronos_elevador_maquina.jpg", dur=2.0, txt=[("CARRO CHEIO, CALOR", "w"), ("E SUBIDA...", "g")]),
  dict(kind="foto", png=q(VW, 6.3, "valv"), dur=1.52, z=(1.1, 1.0), txt=[("ESQUENTAM", "w"), ("O CÂMBIO", "g")]),
  dict(kind="clip", src=VW, ss=7.8, dur_src=0.93, dur=1.84, txt=[("AQUI A TROCA", "w"), ("É COMPLETA", "g")]),
  dict(kind="foto", png=F + "cronos/foto_filtro_novo_x_velho.jpg", dur=2.4, txt=[("CÁRTER DESCE,", "w"), ("FILTRO É TROCADO", "g")]),
  dict(kind="clip", src=VW, ss=8.73, dur_src=1.0, dur=2.21, txt=[("ÓLEO NOVO", "w"), ("NA MÁQUINA", "g")]),
  dict(kind="foto", png=fern, dur=4.83, z=(1.0, 1.06), txt=[("EM DEZEMBRO:", "w"), ("HIGIENIZAÇÃO DO AR", "g"), ("100% GRÁTIS", "r")]),
  dict(kind="foto", png=q(VW, 11.0, "frente"), dur=2.42, z=(1.08, 1.0), txt=[("AQUI NA STAR", "w"), ("A GENTE RESOLVE.", "g")]),
]
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 330); d = ImageDraw.Draw(c)
ctext(d, W, 700, "ANTES DE VIAJAR,", bc(120), WHITE); ctext(d, W, 830, "CHAMA A STAR.", bc(120), GOLD)
ctext(d, W, 1020, "Troca completa do óleo do câmbio automático", mr(38), (225, 226, 228))
ctext(d, W, 1075, "Dezembro: higienização do ar grátis (até 31/12)", mr(38), (225, 226, 228))
pill(d, W / 2, 1180, "EM ATÉ 10X SEM JUROS", bc(64), WHITE, (40, 41, 44), padx=36, pady=16, center=True)
pill(d, W / 2, 1330, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1470, "Estr. dos Bandeirantes, 841", mr(36), MUTED); c.save(f"{WD}/end.png")
voz = R + "2026-12/fontes/estrada/locucao_estrada.mp3" if "voz" in sys.argv else None
OUT = R + "2026-12/lote-2026-12-06/" + ("reel_estrada_fim_de_ano_voz.mp4" if voz else "reel_estrada_fim_de_ano.mp4")
print(montar(C, f"{WD}/end.png", 3.3, "ANTES DE {\\c&H0021C3F0&}VIAJAR", R + "_codigo/audio/trilha_corporativa_m1.mp3",
             OUT, WD, voz=voz, voz_delay=0.0))
