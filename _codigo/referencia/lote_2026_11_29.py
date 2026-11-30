#!/usr/bin/env python3
"""Lote 2026-11-29 (produção da execução de 29/11): dia 06/12 (domingo, dia PAR do teste: story 11h50 e 19h00).
  11h50 "Já passou aqui · Hyundai HB20" (raiz de Fotos Star/foto_2026-11-19_11-37-50.jpg, HB20 branco 2ª geração,
        capa de placa da Star, serviço de 19/11).
  19h00 dica rápida "Tranco na troca de marcha?" com etiquetas VELHO/NOVO
        (Tudo até Outubro 26/IMG_3062.HEIC, tampa/filtro do câmbio velho com óleo x novo nas mãos).
  Feed 16h10: reel do CR-V (script reel_crv_troca_completa.py).
"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
from star_lib import *
from star_lib import SW, SH

R = "/mnt/user-data/uploads/Fotos Star/"
T = R + "Anúncio Star/Tudo até Outubro 26/"
O = "/home/claude/staroleo-instagram/2026-11/lote-2026-11-29/"
os.makedirs(O, exist_ok=True)
o = lambda n: O + n

def topo(src, dst, dy=0):
    """Foto 3:4 na largura do story, colada no alto (dy px), fundo de baixo desfocado (cópia de lote_2026_11_27.py)."""
    im0 = abrir(src); im = im0.resize((SW, round(im0.height * SW / im0.width)), Image.LANCZOS)
    c = Image.new("RGB", (SW, SH), GRAF)
    fundo = im.crop((0, im.height - 300, SW, im.height)).resize((SW, SH)).filter(ImageFilter.GaussianBlur(40))
    c.paste(fundo, (0, 0)); c.paste(im, (0, dy))
    m = Image.new("L", (SW, 160), 0)
    for y in range(160): m.paste(int(255 * y / 159), (0, y, SW, y + 1))
    c.paste(fundo.crop((0, dy + im.height - 160, SW, dy + im.height)), (0, dy + im.height - 160), m)
    c.save(dst, quality=95); return dst

def recorte(src, dst, y1=0.80):
    im = abrir(src); w, h = im.size
    im.crop((0, 0, w, int(h * y1))).save(dst, quality=95)

# 06/12 11h50 HB20
recorte(R + "foto_2026-11-19_11-37-50.jpg", o("_hb.jpg"), y1=0.75)
story_carro(o("_hb.jpg"), "HYUNDAI HB20", o("story_0612_1150_hb20.jpg"), fy=0.12)

# 06/12 19h00 dica rápida
def story_dica(foto, out):
    c = grad(cover(carregar(foto), SW, SH), top=420, top_a=200, bot=760, bot_a=245)
    d = ImageDraw.Draw(c)
    pill(d, SW / 2, 270, "DICA RÁPIDA DA STAR", bc(44), GRAF, GOLD, padx=30, pady=14, center=True)
    pill(d, 320, 450, "VELHO", bc(54), WHITE, (229, 57, 53), padx=30, pady=12, center=True)
    pill(d, 815, 450, "NOVO", bc(54), GRAF, GOLD, padx=30, pady=12, center=True)
    y = 1190
    ctext(d, SW, y, "TRANCO NA TROCA DE MARCHA?", bc(88), WHITE); y += 100
    ctext(d, SW, y, "PODE SER O ÓLEO DO CÂMBIO.", bc(72), GOLD); y += 100
    ctext(d, SW, y, "Chama no WhatsApp que a gente confere", mr(36), WHITE)
    c.save(out, quality=93); return out

topo(T + "IMG_3062.HEIC", o("_dc.jpg"), dy=0)
story_dica(o("_dc.jpg"), o("story_0612_1900_dica_tranco.jpg"))

for n in ["_hb.jpg", "_dc.jpg"]: os.remove(o(n))
folha_previa([o("story_0612_1150_hb20.jpg"), o("story_0612_1900_dica_tranco.jpg")],
             sys.argv[1] if len(sys.argv) > 1 else "/tmp/previa.jpg", larg=540)
print("ok")
