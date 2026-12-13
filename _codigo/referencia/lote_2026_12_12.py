#!/usr/bin/env python3
"""Lote 2026-12-12 (produção diária de 12/12, na nuvem SEM o notebook: só material do repositório).
  19/12 (sáb, ÍMPAR) 11h50 "Já passou aqui · Honda Civic" (Civic prata 7ª geração com a capa da Star: foto do story pronto
                     de 22/10, 2026-10/lote-2026-10-22/story_cambio_civic.jpg, só a parte da foto) + faixa da campanha
                     17h00 campanha "Faltam 12 dias" higienização do ar grátis (filtro novo x velho do Cronos, reel_cronos_ramone_v2 0,5 s)
  Feed 07h10: _codigo/referencia/reel_verdade_ou_mito.py
"""

import sys, os, subprocess
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
import star_lib
from star_lib import *
from star_lib import SW, SH
from PIL import ImageFilter
star_lib.ENDERECO = "Estr. dos Bandeirantes, 841"   # sem o bairro (regra de 18/11)
R = "/home/claude/staroleo-instagram/"
O = R + "2026-12/lote-2026-12-12/"; os.makedirs(O, exist_ok=True); o = lambda n: O + n
TMP = "/home/claude/w1212/f/"; os.makedirs(TMP, exist_ok=True)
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


# 19/12 11h50 Honda Civic (parte da foto do story pronto de 22/10; já tem cor tratada)
p = corta(R + "2026-10/lote-2026-10-22/story_cambio_civic.jpg", 0.0, 0.60, "civic_c.jpg")
story_carro(topo(p, "civic_t.jpg", dy=200), "HONDA CIVIC", o("story_1912_1150_civic.jpg"), fy=0.0, rodape=None)
faixa_campanha(o("story_1912_1150_civic.jpg"))

# 19/12 17h00 faltam 12 dias para o fim da campanha do ar
p = band(CRO, 0.5, "filtro.jpg")
c = grad(Image.open(topo(p, "filtro_t.jpg", dy=230)), top=520, top_a=200, bot=900, bot_a=250); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "FALTAM 12 DIAS", bc(52), GRAF, GOLD, padx=34, pady=14, center=True)
ctext(d, SW, 1110, "TROCOU O ÓLEO DO CÂMBIO?", bc(92), WHITE)
ctext(d, SW, 1215, "GANHA A HIGIENIZAÇÃO", bc(84), GOLD)
ctext(d, SW, 1305, "DO AR-CONDICIONADO", bc(84), GOLD)
pill(d, SW / 2, 1415, "VALE ATÉ 31/12", bc(56), WHITE, RED, padx=34, pady=12, center=True)
ctext(d, SW, 1515, "Óleo novo + filtro novo · agenda no WhatsApp", mr(34), WHITE)
c.save(o("story_1912_1700_faltam12.jpg"), quality=93)

folha_previa([o("story_1912_1150_civic.jpg"), o("story_1912_1700_faltam12.jpg")], "/home/claude/w1212/previa.jpg", larg=360)
print("ok")
