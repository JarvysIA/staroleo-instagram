#!/usr/bin/env python3
"""Lote 2026-12-31 (produção diária de 31/12, rodou às 19h30; pasta Fotos Star ABERTA: nada novo desde 20/12).
Janeiro: SEM a campanha do ar, nunca garantia.
  07/01 (qui) 11h50 "Já passou aqui · Volkswagen" (IMG_2699.HEIC do notebook: VW preto com capa Star, máquina Höche e Motul)
              16h10 FEED reel informativo "Verão no Rio: o calor também pesa no câmbio" (reel_verao_0107.py)
              19h00 venda "Orçamento em até 3 minutos no WhatsApp" (WhatsApp 16/12 15.05.47: filtro velho x novo + balde)
Uso: python3 lote_2026_12_31.py <pasta com IMG_2699.HEIC e a foto do WhatsApp>"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
import star_lib
from star_lib import *
from star_lib import SW, SH
from PIL import ImageOps
star_lib.ENDERECO = "Estr. dos Bandeirantes, 841"
R = "/home/claude/staroleo-instagram/"
src = open(R + "_codigo/referencia/lote_2026_12_18.py").read()
src = src[:src.index("# 25/12 19h00")].replace("2026-12/lote-2026-12-18", "2027-01/lote-2026-12-31").replace("w1812", "w1231")
exec(compile(src, "l18", "exec"))
FS = sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/uploads/Fotos Star/"

def caixa(c, y0, y1):
    c = c.convert("RGBA"); ov = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle((60, y0, SW - 60, y1), 40, fill=(17, 18, 20, 215))
    return Image.alpha_composite(c, ov).convert("RGB")

# 07/01 11h50 Já passou aqui · Volkswagen
im = ImageOps.exif_transpose(abrir(FS + "IMG_2699.HEIC")).convert("RGB")
w, h = im.size; im.crop((0, 0, w, int(h * 0.80))).save(TMP + "vw_c.jpg", quality=96)
story_carro(TMP + "vw_c.jpg", "VOLKSWAGEN", o("story_0701_1150_volkswagen.jpg"), fy=0.0)

# 07/01 19h00 orçamento em 3 minutos
im = ImageOps.exif_transpose(Image.open(FS + "WhatsApp Image 2026-12-16 at 15.05.47.jpeg")).convert("RGB")
w, h = im.size; im.crop((0, int(h * 0.05), w, int(h * 0.70))).save(TMP + "filtro.jpg", quality=97)
c = caixa(base(TMP + "filtro.jpg", "filtro_t.jpg"), 980, 1590); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "TROCA DO ÓLEO DO CÂMBIO", bc(50), GRAF, GOLD, padx=32, pady=14, center=True)
ctext(d, SW, 1030, "ORÇAMENTO EM", bc(116), WHITE)
ctext(d, SW, 1145, "ATÉ 3 MINUTOS", bc(116), GOLD)
ctext(d, SW, 1290, "Manda o modelo e o ano do seu carro", mr(38), WHITE)
ctext(d, SW, 1340, "no WhatsApp (horário comercial).", mr(38), WHITE)
ctext(d, SW, 1430, "Em até 10x sem juros", mr(36), GOLD)
ctext(d, SW, 1500, "Aqui na Star a gente resolve.", mr(34), MUTED)
c.save(o("story_0701_1900_orcamento_3min.jpg"), quality=93)

folha_previa([o("story_0701_1150_volkswagen.jpg"), o("story_0701_1900_orcamento_3min.jpg")], "/home/claude/w1231/previa.jpg", larg=450)
print("ok")
