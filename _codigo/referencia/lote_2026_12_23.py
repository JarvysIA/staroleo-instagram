#!/usr/bin/env python3
"""Lote 2026-12-23 (produção diária de 23/12; a pasta Fotos Star ABRIU pela 1ª vez desde 06/12).
Carros novos de 14 a 18/12 (fotos de WhatsApp da pasta, capa de placa da Star) substituem os stories
"Já passou aqui" feitos com material antigo (prioridade do carro novo):
  26/12 11h50 Citroën C4 Cactus (no lugar do Creta)      28/12 11h50 Nissan Kicks (no lugar do Subaru)
  29/12 11h50 Hyundai HB20 (no lugar da BMW X1)          30/12 11h50 Peugeot 2008 (no lugar da Mercedes)
Todos com a faixa da campanha de dezembro (até 31/12).
"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
R = "/home/claude/staroleo-instagram/"
src = open(R + "_codigo/referencia/lote_2026_12_18.py").read()
src = src[:src.index("# 25/12 19h00")].replace("lote-2026-12-18", "lote-2026-12-23").replace("w1812", "w1223")
exec(compile(src, "l18", "exec"))
F = R + "2026-12/fontes/carros_1214_1218/"
for arq, y0, y1, modelo, out in [
    ("citroen_c4_cactus_1412.jpg", 0.02, 0.62, "CITROËN C4 CACTUS", "story_2612_1150_citroen_c4_cactus.jpg"),
    ("nissan_kicks_prata_1712.jpg", 0.02, 0.62, "NISSAN KICKS", "story_2812_1150_nissan_kicks.jpg"),
    ("hyundai_hb20_1612.jpg", 0.04, 0.64, "HYUNDAI HB20", "story_2912_1150_hyundai_hb20.jpg"),
    ("peugeot_2008_branco_1712.jpg", 0.02, 0.62, "PEUGEOT 2008", "story_3012_1150_peugeot_2008.jpg")]:
    p = topo(corta(F + arq, y0, y1, arq), "t_" + arq)
    story_carro(p, modelo, o(out), fy=0.0, rodape=None)
    faixa_campanha(o(out))
folha_previa([o(x) for x in ["story_2612_1150_citroen_c4_cactus.jpg", "story_2812_1150_nissan_kicks.jpg",
              "story_2912_1150_hyundai_hb20.jpg", "story_3012_1150_peugeot_2008.jpg"]], "/home/claude/w1223/previa.jpg", larg=540)
print("ok")
