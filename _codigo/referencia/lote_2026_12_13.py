#!/usr/bin/env python3
"""Lote 2026-12-13 (produção diária de 13/12, na nuvem SEM o notebook: só material do repositório).
  20/12 (dom, PAR) 11h50 "Já passou aqui · Chevrolet" (Chevrolet prata, parece Cobalt: foto do story pronto de 22/10,
                     2026-10/lote-2026-10-22/story_cambio_chevrolet.jpg, só a parte da foto, placa já borrada) + faixa da campanha
                     19h00 bastidor "Essa é a máquina da troca" (máquina Motul do reel do Creta de 07/12, 8,2 s, faixa 20% a 66%)
  Feed 16h10: _codigo/referencia/reel_semana_do_natal.py
"""

import sys, os, subprocess
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
import star_lib
from star_lib import *
from star_lib import SW, SH
from PIL import ImageFilter
star_lib.ENDERECO = "Estr. dos Bandeirantes, 841"   # sem o bairro (regra de 18/11)
R = "/home/claude/staroleo-instagram/"
O = R + "2026-12/lote-2026-12-13/"; os.makedirs(O, exist_ok=True); o = lambda n: O + n
TMP = "/home/claude/w1313/f/"; os.makedirs(TMP, exist_ok=True)
RED = (229, 57, 53)

def quadro(video, t, nome):
    p = TMP + nome
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", video, "-frames:v", "1", "-q:v", "1", p], check=True)
    return p
def corta(src, y0, y1, nome):
    im = Image.open(src); w, h = im.size; p = TMP + nome
    im.crop((0, int(h * y0), w, int(h * y1))).save(p, quality=97); return p

def faixa_campanha(path):
    c = Image.open(path).convert("RGB"); d = ImageDraw.Draw(c)
    y = 1484
    d.rectangle((0, y, SW, y + 96), fill=(17, 18, 20))
    d.rectangle((0, y, SW, y + 5), fill=GOLD)
    ctext(d, SW, y + 14, "DEZEMBRO: HIGIENIZAÇÃO DO AR GRÁTIS", bc(44), GOLD)
    ctext(d, SW, y + 62, "na troca do óleo do câmbio · até 31/12", mr(26), WHITE)
    c.save(path, quality=93); return path

def story_close(foto, out, selo, l1, l2, apoio, fy=0.5):
    c = grad(cover(carregar(foto), SW, SH, fy=fy), top=420, top_a=200, bot=760, bot_a=245)
    d = ImageDraw.Draw(c)
    pill(d, SW / 2, 270, selo, bc(44), GRAF, GOLD, padx=30, pady=14, center=True)
    y = 1200; f1 = bc(96)
    while d.textlength(l1, font=f1) > SW - 100: f1 = bc(f1.size - 2)
    ctext(d, SW, y, l1, f1, WHITE); y += f1.size + 12
    f2 = bc(72)
    while d.textlength(l2, font=f2) > SW - 100: f2 = bc(f2.size - 2)
    ctext(d, SW, y, l2, f2, GOLD); y += f2.size + 26
    ctext(d, SW, y, apoio, mr(36), WHITE)
    c.save(out, quality=93); return out

CRO = R + "2026-10/lote-2026-10-23/reel_cronos_ramone_v2.mp4"
HOJE = R + "2026-11/lote-2026-11-20/reel_e_hoje_black_friday.mp4"
MER = R + "2026-11/lote-2026-11-15/reel_dica_mercedes_black.mp4"
def topo(src, nome, dy=160, blur=40):
    """Quadro na largura do story, colado no alto (dy), fundo de baixo desfocado: nada de zoom, nada cortado."""
    im = abrir(src); im = im.resize((SW, round(im.height * SW / im.width)), Image.LANCZOS)
    fundo = cover(im, SW, SH).filter(ImageFilter.GaussianBlur(blur))
    c = fundo.copy(); c.paste(im, (0, dy))
    m = Image.new("L", (SW, 140), 0)
    for y in range(140): m.paste(int(255 * y / 139), (0, y, SW, y + 1))
    y2 = dy + im.height - 140; c.paste(fundo.crop((0, y2, SW, y2 + 140)), (0, y2), m)
    m2 = Image.new("L", (SW, 100), 0)
    for y in range(100): m2.paste(int(255 * (1 - y / 99)), (0, y, SW, y + 1))
    c.paste(fundo.crop((0, dy, SW, dy + 100)), (0, dy), m2)
    p = TMP + nome; c.save(p, quality=96); return p
# quadros de reel já têm cor tratada: não aplicar a cor de novo
star_lib.carregar = star_lib.abrir; carregar = star_lib.abrir
band = lambda v, t, nome: corta(quadro(v, t, nome), 0.28, 0.68, nome.replace(".jpg", "_b.jpg"))



CRE = R + "2026-12/lote-2026-12-07/reel_creta_ja_passou.mp4"

# 20/12 11h50 Chevrolet
p = corta(R + "2026-10/lote-2026-10-22/story_cambio_chevrolet.jpg", 0.0, 0.60, "chev_c.jpg")
story_carro(topo(p, "chev_t.jpg", dy=200), "CHEVROLET", o("story_2012_1150_chevrolet.jpg"), fy=0.0, rodape=None)
faixa_campanha(o("story_2012_1150_chevrolet.jpg"))

# 20/12 19h00 bastidor: a máquina da troca
p = corta(quadro(CRE, 8.2, "maq.jpg"), 0.20, 0.66, "maq_b.jpg")
c = grad(Image.open(topo(p, "maq_t.jpg", dy=230)), top=520, top_a=200, bot=900, bot_a=250); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "BASTIDOR DA STAR", bc(52), GRAF, GOLD, padx=34, pady=14, center=True)
ctext(d, SW, 1150, "ESSA É A MÁQUINA", bc(96), WHITE)
ctext(d, SW, 1255, "DA TROCA DO CÂMBIO", bc(84), GOLD)
ctext(d, SW, 1370, "Óleo velho sai, óleo certo entra", mr(38), WHITE)
ctext(d, SW, 1425, "e o nível é conferido no fim.", mr(38), WHITE)
pill(d, SW / 2, 1530, "EM ATÉ 10X SEM JUROS", bc(52), WHITE, (40, 41, 44), padx=30, pady=12, center=True)
c.save(o("story_2012_1900_maquina.jpg"), quality=93)

folha_previa([o("story_2012_1150_chevrolet.jpg"), o("story_2012_1900_maquina.jpg")], "/home/claude/w1313/previa.jpg", larg=360)
print("ok")
