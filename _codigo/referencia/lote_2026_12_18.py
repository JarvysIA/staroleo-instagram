#!/usr/bin/env python3
"""Lote 2026-12-18 (produção diária de 18/12, na nuvem SEM a pasta do notebook: só material do repositório).
  25/12 (sex, Natal) 16h10 FEED: reel "Trocador de calor do Jeep? Radiador de óleo na Star" (já pronto, feito em 16/12 para
                     o anúncio: 2026-12/lote-2026-12-16/reel_jeep_radiador.mp4, Fernando na Renegade com fala real)
                     19h00 campanha "Faltam 6 dias" (filtro novo x velho da Pajero, 2026-12/fontes/carro_1216/foto_filtro_novo_velho.jpg)
  26/12 (sáb)        11h50 "Já passou aqui · Hyundai Creta" (quadro 9,6 s do reel_creta_ja_passou, Creta no elevador com a máquina)
                     19h00 preço confirmado "Troca a partir de R$599,90 em 10x sem juros" + garantia de 90 dias + orçamento em
                           3 minutos (visor da máquina, reel da Pajero 18,4 s)
  27/12 (dom)        11h50 dica rápida "Vai engatar a ré? Espera o carro parar." (óleo velho pingando, reel da Pajero 7,5 s)
                     19h00 campanha "Faltam 4 dias" (balde do reel do Creta 0,5 s)
"""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
import star_lib
from star_lib import *
from star_lib import SW, SH
from PIL import ImageFilter, ImageOps
star_lib.ENDERECO = "Estr. dos Bandeirantes, 841"
R = "/home/claude/staroleo-instagram/"
src = open(R + "_codigo/referencia/lote_2026_12_06.py").read()
exec(compile(src[:src.index("CR = R +")], "l06", "exec"))
O = R + "2026-12/lote-2026-12-18/"; os.makedirs(O, exist_ok=True); o = lambda n: O + n
TMP = "/home/claude/w1812/f/"; os.makedirs(TMP, exist_ok=True)
CRETA = R + "2026-12/lote-2026-12-07/reel_creta_ja_passou.mp4"
PAJ = R + "2026-12/lote-2026-12-16/reel_pajero_ja_passou_voz.mp4"

def topo(src, nome, dy=230, blur=40):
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

def base(p, nome):
    return grad(Image.open(topo(p, nome)), top=520, top_a=200, bot=900, bot_a=250)

def faltam(p, nome, n, out):
    c = base(p, nome); d = ImageDraw.Draw(c)
    pill(d, SW / 2, 260, "CAMPANHA DE DEZEMBRO", bc(52), GRAF, GOLD, padx=34, pady=14, center=True)
    ctext(d, SW, 1110, f"FALTAM {n} DIAS", bc(120), GOLD)
    ctext(d, SW, 1245, "TROCOU O ÓLEO DO CÂMBIO,", bc(76), WHITE)
    ctext(d, SW, 1330, "GANHA A HIGIENIZAÇÃO DO AR", bc(76), WHITE)
    pill(d, SW / 2, 1445, "100% GRÁTIS · ATÉ 31/12", bc(50), WHITE, RED, padx=30, pady=12, center=True)
    ctext(d, SW, 1545, "Em até 10x sem juros · agenda no WhatsApp", mr(34), WHITE)
    c.save(out, quality=93); return out

# 25/12 19h00 faltam 6 dias (filtro da Pajero; foto com rotação EXIF)
im = ImageOps.exif_transpose(Image.open(R + "2026-12/fontes/carro_1216/foto_filtro_novo_velho.jpg")).convert("RGB")
w, h = im.size; im.crop((0, int(h * 0.08), w, int(h * 0.62))).save(TMP + "filtro.jpg", quality=97)
faltam(TMP + "filtro.jpg", "filtro_t.jpg", 6, o("story_2512_1900_faltam6.jpg"))

# 26/12 11h50 Já passou aqui · Hyundai Creta
p = topo(corta(quadro(CRETA, 9.6, "creta.jpg"), 0.18, 0.62, "creta_c.jpg"), "creta_t.jpg")
story_carro(p, "HYUNDAI CRETA", o("story_2612_1150_creta.jpg"), fy=0.0, rodape=None)
faixa_campanha(o("story_2612_1150_creta.jpg"))

# 26/12 19h00 preço e garantia (confirmados pelo Fernando em 16/12 21h40)
p = corta(quadro(PAJ, 18.4, "visor.jpg"), 0.18, 0.62, "visor_c.jpg")
c = base(p, "visor_t.jpg"); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "TROCA DO ÓLEO DO CÂMBIO AUTOMÁTICO", bc(46), GRAF, GOLD, padx=30, pady=14, center=True)
ctext(d, SW, 1050, "a partir de", mr(42), WHITE)
ctext(d, SW, 1105, "R$ 599,90", bc(150), GOLD)
ctext(d, SW, 1265, "EM 10X SEM JUROS", bc(80), WHITE)
pill(d, SW / 2, 1385, "GARANTIA DO SERVIÇO DE 90 DIAS", bc(50), WHITE, RED, padx=30, pady=12, center=True)
ctext(d, SW, 1490, "Orçamento em 3 minutos no WhatsApp", mr(36), WHITE)
ctext(d, SW, 1538, "(horário comercial)", mr(30), MUTED)
c.save(o("story_2612_1900_preco_garantia.jpg"), quality=93)

# 27/12 11h50 dica rápida: ré
p = corta(quadro(PAJ, 7.5, "oleo.jpg"), 0.18, 0.62, "oleo_c.jpg")
c = base(p, "oleo_t.jpg"); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "DICA RÁPIDA", bc(52), GRAF, GOLD, padx=34, pady=14, center=True)
ctext(d, SW, 1060, "VAI ENGATAR A RÉ?", bc(104), WHITE)
ctext(d, SW, 1175, "ESPERA O CARRO PARAR.", bc(104), GOLD)
ctext(d, SW, 1320, "Trocar de D pra R com o carro andando", mr(38), WHITE)
ctext(d, SW, 1372, "força o câmbio automático à toa.", mr(38), WHITE)
ctext(d, SW, 1470, "Aqui na Star a gente resolve.", mr(34), GOLD)
c.save(o("story_2712_1150_dica_re.jpg"), quality=93)

# 27/12 19h00 faltam 4 dias (óleo velho no balde, reel do Creta)
p = corta(quadro(CRETA, 0.5, "balde.jpg"), 0.18, 0.62, "balde_c.jpg")
faltam(p, "balde_t.jpg", 4, o("story_2712_1900_faltam4.jpg"))

folha_previa([o("story_2512_1900_faltam6.jpg"), o("story_2612_1150_creta.jpg"), o("story_2612_1900_preco_garantia.jpg"),
              o("story_2712_1150_dica_re.jpg"), o("story_2712_1900_faltam4.jpg")], "/home/claude/w1812/previa.jpg", larg=540)
print("ok")
