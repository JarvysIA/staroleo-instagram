#!/usr/bin/env python3
"""Lote 2026-12-29 (produção diária de 28/12 às 10h30, segunda rodada do dia; pasta Fotos Star fechada: só repositório).
Janeiro: SEM a campanha do ar, nunca garantia.
  04/01 (seg) 11h50 "Já passou aqui · Hyundai ix35" (foto de 08/12, 2026-12/fontes/ix35_1208/; ix35 livre desde 27/12)
              16h10 FEED reel informativo "Automático, CVT ou automatizado?" (reel_tipos_cambio_0104.py)
              19h00 venda: troca a partir de R$ 599,90 em até 10x sem juros + orçamento em até 3 minutos no WhatsApp
                    (máquina Höche com a maleta, _acervo/agencias/brutos/maquina_hoche_nova_2.mp4 3,0 s)
Uso: python3 lote_2026_12_29.py"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
import star_lib
from star_lib import *
from star_lib import SW, SH
from PIL import ImageOps
star_lib.ENDERECO = "Estr. dos Bandeirantes, 841"
R = "/home/claude/staroleo-instagram/"
src = open(R + "_codigo/referencia/lote_2026_12_18.py").read()
src = src[:src.index("# 25/12 19h00")].replace("lote-2026-12-18", "lote-2026-12-29").replace("w1812", "w1229")
exec(compile(src, "l18", "exec"))

def salva_jpg(p, nome):
    im = ImageOps.exif_transpose(abrir(p)).convert("RGB"); q = TMP + nome; im.save(q, quality=96); return q

# 04/01 11h50 Já passou aqui · Hyundai ix35
p = topo(corta(salva_jpg(R + "2026-12/fontes/ix35_1208/foto_ix35_maquina_havoline.jpg", "ix35.jpg"), 0.0, 0.62, "ix35_c.jpg"), "ix35_t.jpg")
story_carro(p, "HYUNDAI IX35", o("story_0401_1150_hyundai_ix35.jpg"), fy=0.0)

# 04/01 19h00 preço + orçamento em 3 minutos (fatos confirmados pelo Fernando)
p = corta(quadro(R + "_acervo/agencias/brutos/maquina_hoche_nova_2.mp4", 3.0, "hoche.jpg"), 0.0, 0.62, "hoche_c.jpg")
c = base(p, "hoche_t.jpg").convert("RGBA")
ov = Image.new("RGBA", c.size, (0, 0, 0, 0)); ImageDraw.Draw(ov).rounded_rectangle((60, 960, SW - 60, 1590), 40, fill=(17, 18, 20, 215))
c = Image.alpha_composite(c, ov).convert("RGB"); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "TROCA DO ÓLEO DO CÂMBIO", bc(50), GRAF, GOLD, padx=32, pady=14, center=True)
ctext(d, SW, 1030, "A PARTIR DE", bc(80), WHITE)
ctext(d, SW, 1130, "R$ 599,90", bc(150), GOLD)
ctext(d, SW, 1280, "EM ATÉ 10X SEM JUROS", bc(76), WHITE)
ctext(d, SW, 1400, "Orçamento em até 3 minutos no WhatsApp", mr(36), WHITE)
ctext(d, SW, 1448, "(horário comercial)", mr(32), MUTED)
ctext(d, SW, 1530, "Aqui na Star a gente resolve.", mr(34), GOLD)
c.save(o("story_0401_1900_preco_orcamento.jpg"), quality=93)

folha_previa([o(x) for x in ["story_0401_1150_hyundai_ix35.jpg", "story_0401_1900_preco_orcamento.jpg"]],
             "/home/claude/w1229/previa.jpg", larg=400)
print("ok")
