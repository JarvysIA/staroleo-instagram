#!/usr/bin/env python3
"""Lote 2026-12-15 (produção diária de 15/12, na nuvem SEM a pasta do notebook: só material do repositório).
  22/12 (ter, PAR) 11h50 frase de cliente: palavras reais do Lúcio no vídeo dele (reel_depoimento_lucio, 2026-10/lote2):
                     "Que oficina perfeita." / "Hoje tô saindo da loja com o carro cem por cento." Fundo: o próprio quadro
                     bem desfocado e escuro (a parede do vídeo tem o telefone fixo: ilegível no desfoque).
                     16h10 reel "3 sinais" (script reel_tres_sinais.py)
                     19h00 "Natal é sexta: última semana pra agendar" + ar grátis até 31/12 (Havoline no funil, reel do ix35
                     de 08/12 9,5 s, faixa 20% a 66%; só close)
"""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
import star_lib
from star_lib import *
from star_lib import SW, SH
from PIL import ImageFilter
R = "/home/claude/staroleo-instagram/"
O = R + "2026-12/lote-2026-12-15/"; os.makedirs(O, exist_ok=True); o = lambda n: O + n
TMP = "/home/claude/w1512/f/"; os.makedirs(TMP, exist_ok=True)
RED = (229, 57, 53)

def quadro(video, t, nome):
    p = TMP + nome
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", video, "-frames:v", "1", "-q:v", "1", p], check=True)
    return p
def corta(src, y0, y1, nome):
    im = Image.open(src); w, h = im.size; p = TMP + nome
    im.crop((0, int(h * y0), w, int(h * y1))).save(p, quality=97); return p
def topo(src, nome, dy=160, blur=40):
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

# 22/12 11h50 frase de cliente (Lúcio)
LUC = R + "2026-10/lote2/reel_depoimento_lucio.mp4"
f = Image.open(quadro(LUC, 3.0, "luc.jpg")).convert("RGB")
bg = cover(f, SW, SH).filter(ImageFilter.GaussianBlur(60)).point(lambda v: int(v * 0.35))
d = ImageDraw.Draw(bg)
pill(d, SW / 2, 300, "CLIENTE REAL DA STAR", bc(52), GRAF, GOLD, padx=34, pady=14, center=True)
ctext(d, SW, 560, "“", bc(220), GOLD)
ctext(d, SW, 760, "QUE OFICINA", bc(130), WHITE)
ctext(d, SW, 900, "PERFEITA.", bc(130), GOLD)
ctext(d, SW, 1090, "Hoje tô saindo da loja", mr(48), WHITE)
ctext(d, SW, 1152, "com o carro cem por cento.", mr(48), WHITE)
ctext(d, SW, 1260, "Lúcio, cliente da Star", bc(52), MUTED)
logo(bg, 220, (SW - 220) // 2, 1400)
bg.save(o("story_2212_1150_frase_lucio.jpg"), quality=93)

# 22/12 19h00 Natal é sexta: última semana pra agendar
IX = R + "2026-12/lote-2026-12-08/reel_ix35_ja_passou_voz.mp4"
p = corta(quadro(IX, 9.5, "ix.jpg"), 0.20, 0.66, "ix_b.jpg")
c = grad(Image.open(topo(p, "ix_t.jpg", dy=230)), top=520, top_a=200, bot=900, bot_a=250); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "NATAL É SEXTA", bc(52), GRAF, GOLD, padx=34, pady=14, center=True)
ctext(d, SW, 1110, "ÚLTIMA SEMANA PRA", bc(92), WHITE)
ctext(d, SW, 1215, "TROCAR O ÓLEO", bc(92), GOLD)
ctext(d, SW, 1310, "DO CÂMBIO ANTES DA VIAGEM", bc(72), GOLD)
pill(d, SW / 2, 1420, "HIGIENIZAÇÃO DO AR GRÁTIS ATÉ 31/12", bc(46), WHITE, RED, padx=30, pady=12, center=True)
ctext(d, SW, 1515, "Em até 10x sem juros · agenda no WhatsApp", mr(34), WHITE)
c.save(o("story_2212_1900_natal_ultima_semana.jpg"), quality=93)

folha_previa([o("story_2212_1150_frase_lucio.jpg"), o("story_2212_1900_natal_ultima_semana.jpg")], "/home/claude/w1512/previa.jpg", larg=540)
print("ok")
