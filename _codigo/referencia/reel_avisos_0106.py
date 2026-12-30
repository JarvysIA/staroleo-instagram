#!/usr/bin/env python3
"""Reel HUMOR "Seu câmbio tentando te avisar" (feed 06/01/2027 16h10), produção diária de 30/12/2026.
Escada de avisos (sinais confirmados pelo Fernando em 21/12: tranco, demora pra engatar, trepidação, óleo escuro com cheiro
de queimado) e a piada "Você: 'deve ser normal...'". Sem locução (humor), só textões e trilha_divertida (último uso 03/01;
o reel anterior, 05/01, usa a trilha_informativo_calma). Cenas: 3 fotos de IA (seedream-5-lite, 2026-12/fontes/habitos_avisos/)
+ b-roll do acervo das agências. Termina com pergunta. Janeiro: sem campanha, sem garantia.
Uso: python3 reel_avisos_0106.py <saída.mp4>"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; A = R + "_acervo/agencias/brutos/"
F = R + "2026-12/fontes/habitos_avisos/"
WD = "/home/claude/w1230/av"; os.makedirs(WD, exist_ok=True)
OUT = os.path.abspath(sys.argv[1])
MUS = R + "_codigo/audio/trilha_divertida.mp3"
def cl(src, ss, dur, txt): return dict(kind="clip", src=src, ss=ss, dur_src=dur, dur=dur, txt=txt)
def ft(png, dur, txt, z=(1.0, 1.10)): return dict(kind="foto", png=png, dur=dur, z=z, txt=txt)
C = [
  ft(F + "ia_alavanca.png", 2.4, [("SEU CÂMBIO TENTANDO", "w"), ("TE AVISAR:", "g")]),
  cl(A + "mecanico_embaixo_carro.mp4", 0.5, 2.0, [("AVISO 1:", "r"), ("UM TRANQUINHO", "w")]),
  cl(A + "maquina_hoche_nova_2.mp4", 3.8, 2.0, [("AVISO 2:", "r"), ("DEMORA PRA ENGATAR", "w")]),
  ft(F + "ia_transito.png", 2.2, [("AVISO 3:", "r"), ("TREPIDAÇÃO NO TRÂNSITO", "w")]),
  cl(A + "visor_oleo_velho_novo.mp4", 3.0, 2.4, [("AVISO 4:", "r"), ("ÓLEO ESCURO", "w"), ("CHEIRO DE QUEIMADO", "w")]),
  ft(F + "ia_deve_ser_normal.png", 3.0, [("VOCÊ:", "w"), ("\"DEVE SER NORMAL...\"", "g")], z=(1.0, 1.06)),
  cl(A + "mecanico_protetor_carter_2.mp4", 0.0, 2.4, [("NÃO ESPERA ELE", "w"), ("PARAR DE VEZ", "g")]),
]
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 260); d = ImageDraw.Draw(c)
ctext(d, W, 540, "QUAL AVISO O SEU", bc(96), WHITE); ctext(d, W, 640, "JÁ DEU?", bc(96), GOLD)
ctext(d, W, 820, "AQUI NA STAR", bc(100), WHITE); ctext(d, W, 925, "A GENTE RESOLVE.", bc(100), GOLD)
ctext(d, W, 1070, "Avaliação do óleo do câmbio grátis", mr(38), WHITE)
ctext(d, W, 1120, "Em até 10x sem juros", mr(34), MUTED)
pill(d, W / 2, 1240, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1380, "Estr. dos Bandeirantes, 841", mr(34), MUTED); c.save(f"{WD}/end.png")
res = montar(C, f"{WD}/end.png", 3.2, "STAR {\\c&H0021C3F0&}ÓLEO", MUS, OUT, WD, size=104)
print("ok", res)
