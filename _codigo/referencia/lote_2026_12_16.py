#!/usr/bin/env python3
"""Lote 2026-12-16 (produção diária de 16/12, na nuvem SEM a pasta do notebook: só material do repositório).
  23/12 (qua, ÍMPAR) 07h10 reel de venda "Calorão e o ar com cheiro ruim?" (script reel_ar_calor.py)
                     11h50 pneus Crystone "Vai viajar no Natal?" a partir de R$ 199,90 no pix, montagem grátis
                           (foto do pneu 225/65R17 do story de 21/10, 2026-10/lote1/story_pneus.jpg, só a parte da foto)
                     17h00 campanha "Faltam 8 dias" (Motul Multi CVTF na mão, reel_cortes_cambio_ritmo 5,1 s)
  24/12 (qui, PAR)   11h50 dica de viagem "Descendo a serra? Nunca em N" (máquina Motul, reel_cortes_cambio_ritmo 8,4 s)
                     19h00 "Feliz Natal" com o Fernando no balcão (2026-10/fontes/fernando_balcao.jpg)
"""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
from star_lib import *
from star_lib import SW, SH
from PIL import ImageFilter
R = "/home/claude/staroleo-instagram/"
O = R + "2026-12/lote-2026-12-16/"; os.makedirs(O, exist_ok=True); o = lambda n: O + n
TMP = "/home/claude/w1612/f/"; os.makedirs(TMP, exist_ok=True)
RED = (229, 57, 53)
VW = R + "2026-11/lote-2026-11-27/reel_cortes_cambio_ritmo.mp4"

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

# 23/12 11h50 pneus Crystone
p = corta(R + "2026-10/lote1/story_pneus.jpg", 0.02, 0.50, "pneu.jpg")
c = grad(Image.open(topo(p, "pneu_t.jpg", dy=230)), top=520, top_a=200, bot=900, bot_a=250); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "VAI VIAJAR NO NATAL?", bc(52), GRAF, GOLD, padx=34, pady=14, center=True)
ctext(d, SW, 1080, "PNEUS CRYSTONE", bc(96), WHITE)
ctext(d, SW, 1185, "a partir de", mr(40), WHITE)
ctext(d, SW, 1235, "R$ 199,90 NO PIX", bc(120), GOLD)
pill(d, SW / 2, 1395, "MONTAGEM GRÁTIS", bc(52), WHITE, RED, padx=30, pady=12, center=True)
ctext(d, SW, 1500, "Manda a medida do seu pneu no WhatsApp", mr(34), WHITE)
c.save(o("story_2312_1150_pneus.jpg"), quality=93)

# 23/12 17h00 faltam 8 dias
p = corta(quadro(VW, 5.1, "motul.jpg"), 0.04, 0.50, "motul_b.jpg")
c = grad(Image.open(topo(p, "motul_t.jpg", dy=230)), top=520, top_a=200, bot=900, bot_a=250); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "CAMPANHA DE DEZEMBRO", bc(52), GRAF, GOLD, padx=34, pady=14, center=True)
ctext(d, SW, 1110, "FALTAM 8 DIAS", bc(120), GOLD)
ctext(d, SW, 1245, "TROCOU O ÓLEO DO CÂMBIO,", bc(76), WHITE)
ctext(d, SW, 1330, "GANHA A HIGIENIZAÇÃO DO AR", bc(76), WHITE)
pill(d, SW / 2, 1445, "100% GRÁTIS · ATÉ 31/12", bc(50), WHITE, RED, padx=30, pady=12, center=True)
ctext(d, SW, 1545, "Em até 10x sem juros · agenda no WhatsApp", mr(34), WHITE)
c.save(o("story_2312_1700_faltam8.jpg"), quality=93)

# 24/12 11h50 dica de viagem: serra
p = corta(quadro(VW, 8.4, "maq.jpg"), 0.12, 0.62, "maq_b.jpg")
c = grad(Image.open(topo(p, "maq_t.jpg", dy=230)), top=520, top_a=200, bot=900, bot_a=250); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "DICA RÁPIDA DE VIAGEM", bc(52), GRAF, GOLD, padx=34, pady=14, center=True)
ctext(d, SW, 1060, "DESCENDO A SERRA?", bc(104), WHITE)
ctext(d, SW, 1175, "NUNCA EM N.", bc(120), GOLD)
ctext(d, SW, 1320, "Deixa em D. Se o carro tiver modo manual,", mr(38), WHITE)
ctext(d, SW, 1372, "usa uma marcha mais baixa pra segurar no motor", mr(38), WHITE)
ctext(d, SW, 1424, "e poupar o freio.", mr(38), WHITE)
ctext(d, SW, 1520, "Boa viagem! Aqui na Star a gente resolve.", mr(34), GOLD)
c.save(o("story_2412_1150_dica_serra.jpg"), quality=93)

# 24/12 19h00 Feliz Natal
p = corta(R + "2026-10/fontes/fernando_balcao.jpg", 0.0, 0.62, "fern.jpg")
c = grad(Image.open(topo(p, "fern_t.jpg", dy=230)), top=520, top_a=150, bot=900, bot_a=255); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "24 DE DEZEMBRO", bc(52), GRAF, GOLD, padx=34, pady=14, center=True)
ctext(d, SW, 1110, "FELIZ NATAL!", bc(140), GOLD)
ctext(d, SW, 1280, "Obrigado por confiar o seu carro à Star.", mr(40), WHITE)
ctext(d, SW, 1336, "Um Natal de paz pra você e sua família.", mr(40), WHITE)
ctext(d, SW, 1430, "Fernando e toda a equipe Star", bc(56), MUTED)
c.save(o("story_2412_1900_feliz_natal.jpg"), quality=93)

folha_previa([o("story_2312_1150_pneus.jpg"), o("story_2312_1700_faltam8.jpg"), o("story_2412_1150_dica_serra.jpg"),
              o("story_2412_1900_feliz_natal.jpg")], "/home/claude/w1612/previa.jpg", larg=540)
print("ok")
