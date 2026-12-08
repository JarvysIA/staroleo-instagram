#!/usr/bin/env python3
"""Lote 2026-12-08 (material do ix35 gravado pelo Fernando em 08/12): story "Já passou aqui · Hyundai ix35"
(foto do ix35 branco no elevador com a máquina Motul, Havoline ATF e Lubrax; capa de placa da Star) com a faixa
da campanha de dezembro. Reel do feed: _codigo/referencia/reel_ix35_1208.py."""
import sys
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
import star_lib
from star_lib import *
star_lib.ENDERECO = "Estr. dos Bandeirantes, 841"
R = "/home/claude/staroleo-instagram/"
src = open(R + "_codigo/referencia/lote_2026_12_06.py").read()
exec(compile(src[:src.index("CR = R +")], "l06", "exec"))
O = R + "2026-12/lote-2026-12-08/"
out = O + "story_1312_1150_ix35.jpg"
story_carro(R + "2026-12/fontes/ix35_1208/foto_ix35_maquina_havoline.jpg", "HYUNDAI IX35", out, fy=0.05, rodape=None)
faixa_campanha(out); print(out)
