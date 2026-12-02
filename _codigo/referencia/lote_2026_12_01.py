#!/usr/bin/env python3
"""Lote 2026-12-01 (produção diária de 01/12, noite): stories de 07, 08 e 09/12 (teste de horário).
  07/12 (seg, ÍMPAR) 11h50 "Já passou aqui · Citroën" (Tudo até Outubro 26/IMG_3690, só a marca; inédito no perfil:
        o story Black de 30/11 não saiu) · 17h00 bastidor "Qual desses está no seu câmbio?" VELHO/NOVO (IMG_2753).
  08/12 (ter, PAR) 11h50 "Já passou aqui · Toyota Corolla" (IMG_2613, prata 11ª geração) · 19h00 dica rápida
        "Na descida, deixe em D" (fundo IMG_3065, tampas velha x nova). Feed 16h10: reel_filtro_do_cambio.py.
  09/12 (qua, ÍMPAR) 11h50 "Já passou aqui · Renault Fluence" (raiz/foto_2026-11-19_12-46-21.jpg) ·
        17h00 "Em até 10x sem juros" (fundo IMG_4235, filtro novo x velho nas mãos).
"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
from star_lib import *
from star_lib import SW, SH

R = "/mnt/user-data/uploads/Fotos Star/"
T = R + "Anúncio Star/Tudo até Outubro 26/"
O = "/home/claude/staroleo-instagram/2026-12/lote-2026-12-01/"
os.makedirs(O, exist_ok=True)
o = lambda n: O + n

def topo(src, dst, dy=0):
    """Foto 3:4 na largura do story, colada no alto, fundo de baixo desfocado (de lote_2026_11_27.py)."""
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

def story_close(foto, out, selo, l1, l2, apoio, etiquetas=None):
    c = grad(cover(carregar(foto), SW, SH), top=420, top_a=200, bot=760, bot_a=245)
    d = ImageDraw.Draw(c)
    pill(d, SW / 2, 270, selo, bc(44), GRAF, GOLD, padx=30, pady=14, center=True)
    if etiquetas:
        (x1, y1, t1), (x2, y2, t2) = etiquetas
        pill(d, x1, y1, t1, bc(54), WHITE, (229, 57, 53), padx=30, pady=12, center=True)
        pill(d, x2, y2, t2, bc(54), GRAF, GOLD, padx=30, pady=12, center=True)
    y = 1200
    f1 = bc(96)
    while d.textlength(l1, font=f1) > SW - 100: f1 = bc(f1.size - 2)
    ctext(d, SW, y, l1, f1, WHITE); y += f1.size + 12
    f2 = bc(72)
    while d.textlength(l2, font=f2) > SW - 100: f2 = bc(f2.size - 2)
    ctext(d, SW, y, l2, f2, GOLD); y += f2.size + 26
    ctext(d, SW, y, apoio, mr(36), WHITE)
    c.save(out, quality=93); return out

# 07/12 11h50 Citroën
recorte(T + "IMG_3690.HEIC", o("_ci.jpg"), y1=0.78)
story_carro(o("_ci.jpg"), "CITROËN", o("story_0712_1150_citroen.jpg"), fy=0.10)

# 07/12 17h00 bastidor
topo(T + "IMG_2753.HEIC", o("_b7.jpg"), dy=0)
story_close(o("_b7.jpg"), o("story_0712_1700_bastidor_filtro.jpg"), "BASTIDOR DA STAR",
            "QUAL DESSES ESTÁ NO SEU CÂMBIO?", "NA STAR, O FILTRO É TROCADO.",
            "Troca completa do óleo do câmbio automático",
            etiquetas=((330, 560, "VELHO"), (760, 400, "NOVO")))

# 08/12 11h50 Corolla
recorte(T + "IMG_2613.HEIC", o("_co.jpg"), y1=0.78)
story_carro(o("_co.jpg"), "TOYOTA COROLLA", o("story_0812_1150_corolla.jpg"), fy=0.10)

# 08/12 19h00 dica rápida
topo(T + "IMG_3065.HEIC", o("_d8.jpg"), dy=0)
story_close(o("_d8.jpg"), o("story_0812_1900_dica_descida.jpg"), "DICA RÁPIDA DA STAR",
            "NA DESCIDA, DEIXE EM D.", "EM N VOCÊ PERDE O FREIO MOTOR.",
            "Câmbio automático cuidado dura mais")

# 09/12 11h50 Fluence
recorte(R + "foto_2026-11-19_12-46-21.jpg", o("_fl.jpg"), y1=0.75)
story_carro(o("_fl.jpg"), "RENAULT FLUENCE", o("story_0912_1150_fluence.jpg"), fy=0.12)

# 09/12 17h00 10x sem juros
topo(T + "IMG_4235.HEIC", o("_x9.jpg"), dy=0)
story_close(o("_x9.jpg"), o("story_0912_1700_10x.jpg"), "TROCA COMPLETA DO ÓLEO DO CÂMBIO",
            "EM ATÉ 10X SEM JUROS", "ÓLEO NOVO + FILTRO NOVO",
            "Manda o modelo do seu carro no WhatsApp")

for n in ["_ci.jpg", "_b7.jpg", "_co.jpg", "_d8.jpg", "_fl.jpg", "_x9.jpg"]: os.remove(o(n))
folha_previa([o(x) for x in ["story_0712_1150_citroen.jpg", "story_0712_1700_bastidor_filtro.jpg",
              "story_0812_1150_corolla.jpg", "story_0812_1900_dica_descida.jpg",
              "story_0912_1150_fluence.jpg", "story_0912_1700_10x.jpg"]],
             sys.argv[1] if len(sys.argv) > 1 else "/tmp/previa.jpg", larg=360)
print("ok")
