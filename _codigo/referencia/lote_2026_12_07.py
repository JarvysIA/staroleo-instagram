#!/usr/bin/env python3
"""Lote 2026-12-07 (material do Creta enviado pelo Fernando no chat em 07/12 às 23h33).
- Story 10/12 11h50 "Já passou aqui · Hyundai Creta" REFEITO com a foto nova (Creta nova geração com a máquina Motul e
  9 Mobil ATF), no lugar do quadro antigo do reel de 26/10. Mesma faixa da campanha de dezembro.
- Reel do feed: _codigo/referencia/reel_creta_1207.py."""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo"); sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo/referencia")
import star_lib
from star_lib import *
star_lib.ENDERECO = "Estr. dos Bandeirantes, 841"
R = "/home/claude/staroleo-instagram/"; O = R + "2026-12/lote-2026-12-07/"
import importlib.util
spec = importlib.util.spec_from_file_location("l06", R + "_codigo/referencia/lote_2026_12_06.py")
src = open(R + "_codigo/referencia/lote_2026_12_06.py").read()
cut = src.index("CR = R +")          # só as funções do lote de 06/12, sem refazer as peças
exec(compile(src[:cut], "l06", "exec"))
O = R + "2026-12/lote-2026-12-07/"   # o exec acima troca O para o lote de 06/12
out = O + "story_1012_1150_creta_v2.jpg"
story_carro(R + "2026-12/fontes/creta_1207/foto_creta_maquina_mobil.jpg", "HYUNDAI CRETA", out, fy=0.12, rodape=None)
faixa_campanha(out)
print(out)
