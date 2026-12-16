#!/usr/bin/env python3
"""Lote 2026-12-16 (material da Pajero Full gravado pelo Fernando em 16/12): story "Já passou aqui · Pajero Full"
(quadro do IMG_7087: Pajero prata na vala, capô aberto, capa de placa da Star) com a faixa da campanha de dezembro.
Reel do feed: _codigo/referencia/reel_pajero_1216.py."""
import sys
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
import star_lib
from star_lib import *
star_lib.ENDERECO = "Estr. dos Bandeirantes, 841"
R = "/home/claude/staroleo-instagram/"
src = open(R + "_codigo/referencia/lote_2026_12_06.py").read()
exec(compile(src[:src.index("CR = R +")], "l06", "exec"))
O = R + "2026-12/lote-2026-12-16/"
out = O + "story_pajero_full.jpg"
story_carro(R + "2026-12/fontes/carro_1216/foto_pajero_vala.jpg", "PAJERO FULL", out, fy=0.25, rodape=None)
faixa_campanha(out); print(out)
