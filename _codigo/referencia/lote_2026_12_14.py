#!/usr/bin/env python3
"""Lote 2026-12-14 (produção diária de 14/12, na nuvem SEM o notebook: só material do repositório).
  21/12 (seg, ÍMPAR) 11h50 dica rápida "Parou no semáforo? Deixa em D com o pé no freio." (óleo velho pingando sob o
                     Peugeot 2008, reel de 08/12 4,5 s, faixa 20% a 66%; só close, carro não identificável)
                     17h00 campanha "Faltam 10 dias" (óleo velho caindo no balde, reel do Creta de 07/12 0,3 s, faixa 18% a 64%)
"""

import sys, os, subprocess
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
import star_lib
from star_lib import *
from star_lib import SW, SH
from PIL import ImageFilter
star_lib.ENDERECO = "Estr. dos Bandeirantes, 841"   # sem o bairro (regra de 18/11)
R = "/home/claude/staroleo-instagram/"
O = R + "2026-12/lote-2026-12-14/"; os.makedirs(O, exist_ok=True); o = lambda n: O + n
TMP = "/home/claude/w1414/f/"; os.makedirs(TMP, exist_ok=True)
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

CRE = R + "2026-12/lote-2026-12-07/reel_creta_ja_passou.mp4"
PEU = R + "2026-12/lote-2026-12-08/reel_peugeot2008_ja_passou_voz.mp4"

# 21/12 11h50 dica rápida: semáforo
p = corta(quadro(PEU, 4.5, "peu.jpg"), 0.20, 0.66, "peu_b.jpg")
c = grad(Image.open(topo(p, "peu_t.jpg", dy=230)), top=520, top_a=200, bot=1000, bot_a=255); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "DICA RÁPIDA DA STAR", bc(52), GRAF, GOLD, padx=34, pady=14, center=True)
ctext(d, SW, 1130, "PAROU NO SEMÁFORO?", bc(100), WHITE)
ctext(d, SW, 1240, "DEIXA EM D", bc(92), GOLD)
ctext(d, SW, 1335, "COM O PÉ NO FREIO.", bc(92), GOLD)
ctext(d, SW, 1450, "Não precisa ficar passando pro N", mr(38), WHITE)
ctext(d, SW, 1502, "a cada parada.", mr(38), WHITE)
c.save(o("story_2112_1150_dica_semaforo.jpg"), quality=93)

# 21/12 17h00 faltam 10 dias para o fim da campanha do ar
p = corta(quadro(CRE, 0.3, "cre.jpg"), 0.18, 0.64, "cre_b.jpg")
c = grad(Image.open(topo(p, "cre_t.jpg", dy=230)), top=520, top_a=200, bot=900, bot_a=250); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "FALTAM 10 DIAS", bc(52), GRAF, GOLD, padx=34, pady=14, center=True)
ctext(d, SW, 1110, "TROCOU O ÓLEO DO CÂMBIO?", bc(92), WHITE)
ctext(d, SW, 1215, "GANHA A HIGIENIZAÇÃO", bc(84), GOLD)
ctext(d, SW, 1305, "DO AR-CONDICIONADO", bc(84), GOLD)
pill(d, SW / 2, 1415, "VALE ATÉ 31/12", bc(56), WHITE, RED, padx=34, pady=12, center=True)
ctext(d, SW, 1515, "Em até 10x sem juros · agenda no WhatsApp", mr(34), WHITE)
c.save(o("story_2112_1700_faltam10.jpg"), quality=93)

folha_previa([o("story_2112_1150_dica_semaforo.jpg"), o("story_2112_1700_faltam10.jpg")], "/home/claude/w1414/previa.jpg", larg=540)
print("ok")
