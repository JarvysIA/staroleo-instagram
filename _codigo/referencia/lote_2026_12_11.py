#!/usr/bin/env python3
"""Lote 2026-12-11 (produção diária de 11/12, na nuvem SEM o notebook: só material do repositório).
Stories de 18/12 (sexta, PAR): 11h50 dica rápida "Mancha de óleo embaixo do carro?" (VW, cárter sob o carro, reel_cortes_cambio_tokyo_sem_audio 1,0 s)
  e 19h00 "Manda o modelo do carro, a gente passa o valor" (óleo escorrendo no balde medidor, mesmo reel 7,6 s), casados com o reel "Quanto custa" das 16h10.
"""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
import star_lib
from star_lib import *
from star_lib import SW, SH
from PIL import ImageFilter
star_lib.ENDERECO = "Estr. dos Bandeirantes, 841"   # sem o bairro (regra de 18/11)
R = "/home/claude/staroleo-instagram/"
O = R + "2026-12/lote-2026-12-11/"; os.makedirs(O, exist_ok=True); o = lambda n: O + n
TMP = "/home/claude/w1112/f/"; os.makedirs(TMP, exist_ok=True)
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
VW = R + "2026-11/lote-2026-11-27/reel_cortes_cambio_tokyo_sem_audio.mp4"
star_lib.carregar = star_lib.abrir; carregar = star_lib.abrir
# quadros 9:16 inteiros (sem texto até 11,6 s): só a faixa 10% a 72% vai no alto
fx = lambda t, nome: corta(quadro(VW, t, nome), 0.10, 0.72, nome.replace(".jpg", "_b.jpg"))
story_close(topo(fx(1.0, "carter.jpg"), "carter_t.jpg", dy=200), o("story_1812_1150_dica_vazamento.jpg"), "DICA RÁPIDA DA STAR",
            "MANCHA DE ÓLEO NA GARAGEM?", "PODE SER VAZAMENTO NO CÂMBIO.",
            "Não espera piorar: chama no WhatsApp")
story_close(topo(corta(quadro(VW, 7.6, "balde.jpg"), 0.42, 0.98, "balde_b.jpg"), "balde_t.jpg", dy=160), o("story_1812_1900_manda_modelo.jpg"), "QUANTO CUSTA A TROCA?",
            "MANDA O MODELO DO CARRO.", "A GENTE PASSA O VALOR.",
            "Em dezembro: higienização do ar grátis (até 31/12)")
folha_previa([o("story_1812_1150_dica_vazamento.jpg"), o("story_1812_1900_manda_modelo.jpg")], "/home/claude/w1112/previa_stories.jpg", larg=400)
print("ok")
