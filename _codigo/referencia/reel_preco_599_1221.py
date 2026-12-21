#!/usr/bin/env python3
"""Reel de ANÚNCIO "Troca de óleo de câmbio automático a partir de R$ 599,90 em até 10x sem juros" (21/12/2026).
Pedido do Fernando (21/12 09h35): "TROCA DE ÓLEO DE CÂMBIO AUTOMÁTICO A PARTIR DE R$599,90 EM ATÉ 10X SEM JUROS.
Não mencionar garantia. Faça seu orçamento agora, respondemos em até 3 min." Só material do acervo das agências
(_acervo/agencias/brutos: visor, máquina Höche, kit de adaptadores, mecânicos). NÃO usar oficina_ampla_elevadores:
a 5,5 s aparece o fixo na parede. Locução John Edgard 18,4 s (flow tkvXZFI7VLcDOQV9TgkL, 168 créditos;
2026-12/fontes/preco_599/locucao_preco_599.mp3), textões no tempo das palavras, trilha r15mil."""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
from reel_lib_textoes import *
from star_lib import logo, ctext, pill, bc, mr, GOLD, GRAF, WHITE, MUTED, WA
from PIL import Image, ImageDraw
R = "/home/claude/staroleo-instagram/"; A = R + "_acervo/agencias/brutos/"; WD = "/home/claude/w1221/preco"; os.makedirs(WD, exist_ok=True)
def cl(n, ss, dur, txt): return dict(kind="clip", src=A + n + ".mp4", ss=ss, dur_src=dur, dur=dur, txt=txt)
# frases: 0 | 1.72 "a partir de" | 5.52 "em até dez" | 7.76 "troca completa" | 9.76 "com o óleo" | 11.73 "faz seu" | 13.92 "a gente responde" | 16.35 "aqui na star" | fim 18.45
C = [
  cl("visor_oleo_velho_novo", 0.3, 1.72, [("TROCA DE ÓLEO DO", "w"), ("CÂMBIO AUTOMÁTICO", "g")]),
  cl("maquina_hoche_nova_2", 0.0, 3.80, [("A PARTIR DE", "w"), ("R$ 599,90", "g")]),
  cl("kit_adaptadores_1", 0.5, 2.24, [("EM ATÉ 10X", "w"), ("SEM JUROS", "g")]),
  cl("maquina_hoche_detalhe", 1.0, 2.00, [("TROCA COMPLETA", "w"), ("NA MÁQUINA", "g")]),
  cl("visor_oleo_velho_novo", 4.0, 1.97, [("ÓLEO CERTO", "w"), ("PRO SEU CARRO", "g")]),
  cl("mecanico_protetor_carter_2", 0.0, 2.19, [("FAÇA SEU ORÇAMENTO", "w"), ("PELO WHATSAPP", "g")]),
  cl("mecanico_embaixo_carro", 2.4, 2.43, [("RESPONDEMOS EM", "w"), ("ATÉ 3 MINUTOS", "g")]),
  cl("maquina_hoche_nova_1", 0.0, 2.10, [("AQUI NA STAR", "w"), ("A GENTE RESOLVE.", "g")]),
]
c = Image.new("RGB", (W, H), GRAF); logo(c, 240, (W - 240) // 2, 300); d = ImageDraw.Draw(c)
ctext(d, W, 640, "TROCA DE ÓLEO DO", bc(96), WHITE); ctext(d, W, 745, "CÂMBIO AUTOMÁTICO", bc(96), WHITE)
ctext(d, W, 860, "A PARTIR DE", bc(70), (225, 226, 228)); ctext(d, W, 935, "R$ 599,90", bc(170), GOLD)
pill(d, W / 2, 1180, "EM ATÉ 10X SEM JUROS", bc(64), WHITE, (40, 41, 44), padx=36, pady=16, center=True)
pill(d, W / 2, 1330, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=36, pady=20, center=True)
ctext(d, W, 1460, "Respondemos em até 3 minutos (horário comercial)", mr(36), (225, 226, 228))
ctext(d, W, 1520, "Estr. dos Bandeirantes, 841", mr(36), MUTED); c.save(f"{WD}/end.png")
OUT = R + "2026-12/lote-2026-12-21/reel_preco_599.mp4"
print(montar(C, f"{WD}/end.png", 3.4, "CÂMBIO AUTOMÁTICO · {\\c&H0021C3F0&}10X SEM JUROS", R + "_codigo/audio/trilha_r15mil.mp3",
             OUT, WD, voz=R + "2026-12/fontes/preco_599/locucao_preco_599.mp3", voz_delay=0.0))
