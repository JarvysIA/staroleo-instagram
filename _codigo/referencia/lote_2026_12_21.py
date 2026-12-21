#!/usr/bin/env python3
"""Lote 2026-12-21 (produção diária de 21/12, na nuvem SEM a pasta do notebook: repositório + acervo das agências).
  28/12 (seg) 11h50 "Já passou aqui · Subaru Impreza" (quadro 7,0 s do editado subaru_impreza_caixa_nova.mp4, sem legenda da agência,
                     capa de placa da Star; 62% de cima) com a faixa da campanha
              16h10 FEED reel prova social (ver reel_prova_social_1221.py)
              19h00 campanha "Faltam 3 dias" (kit de adaptadores, _acervo/agencias/brutos/kit_adaptadores_2.mp4 4,5 s)
"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
R = "/home/claude/staroleo-instagram/"
src = open(R + "_codigo/referencia/lote_2026_12_18.py").read()
src = src[:src.index("# 25/12 19h00")].replace("lote-2026-12-18", "lote-2026-12-21").replace("w1812", "w1221")
exec(compile(src, "l18", "exec"))
SUB = R + "_acervo/agencias/editados/subaru_impreza_caixa_nova.mp4"
KIT = R + "_acervo/agencias/brutos/kit_adaptadores_2.mp4"
p = topo(corta(quadro(SUB, 7.0, "sub.jpg"), 0.0, 0.62, "sub_c.jpg"), "sub_t.jpg")
story_carro(p, "SUBARU IMPREZA", o("story_2812_1150_subaru.jpg"), fy=0.0, rodape=None)
faixa_campanha(o("story_2812_1150_subaru.jpg"))
p = corta(quadro(KIT, 4.5, "kit.jpg"), 0.15, 0.62, "kit_c.jpg")
faltam(p, "kit_t.jpg", 3, o("story_2812_1900_faltam3.jpg"))
folha_previa([o("story_2812_1150_subaru.jpg"), o("story_2812_1900_faltam3.jpg")], "/home/claude/w1221/previa.jpg", larg=540)
print("ok")
