#!/usr/bin/env python3
"""Lote 2026-12-10 (produção diária de 10/12, na nuvem SEM o notebook: só material do repositório).
Stories que faltavam de 13 a 17/12 (campanha de dezembro: higienização do ar grátis até 31/12):
  13/12 (dom, ÍMPAR) 17h00 bastidor "Isso é óleo vencido" (borra no cárter do Cronos, reel_cronos_ramone_v2 8,8 s, faixa do meio)
  14/12 (seg, PAR)   19h00 pneus Crystone a partir de R$ 199,90 no pix, montagem grátis (foto do story de 04/12, só a parte da foto)
  15/12 (ter, ÍMPAR) 11h50 "Já passou aqui · Fiat Toro" (reel_e_hoje_black_friday 0,6 s, parte de cima sem textos)
                     17h00 dica rápida "Cada câmbio tem o seu óleo" (Motul Multi CVTF na mão, reel_cronos_ramone_v2 10,5 s)
  16/12 (qua, PAR)   11h50 "Já passou aqui · Mercedes-Benz" (Fernando na frente do Classe C, reel_dica_mercedes_black 4 s)
                     19h00 campanha "Só até 31/12" (máquina Höche com os Mobil, reel_e_hoje_black_friday 16 s)
  17/12 (qui, ÍMPAR) 11h50 "Já passou aqui · Honda Fit" (reel_e_hoje_black_friday 8,5 s, parte de cima)
                     17h00 "Em até 10x sem juros" (óleo novo no funil, reel_cronos_ramone_v2 12,8 s)
"""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
import star_lib
from star_lib import *
from star_lib import SW, SH
from PIL import ImageFilter
star_lib.ENDERECO = "Estr. dos Bandeirantes, 841"   # sem o bairro (regra de 18/11)
R = "/home/claude/staroleo-instagram/"
O = R + "2026-12/lote-2026-12-10/"; os.makedirs(O, exist_ok=True); o = lambda n: O + n
TMP = "/home/claude/w1012/f/"; os.makedirs(TMP, exist_ok=True)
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

# 13/12 17h00 bastidor: borra no cárter
story_close(topo(band(CRO, 8.8, "borra.jpg"), "borra_t.jpg", dy=230), o("story_1312_1700_bastidor_borra.jpg"), "BASTIDOR DA STAR",
            "ISSO É ÓLEO VENCIDO.", "O CÁRTER DESCE E A BORRA SAI.",
            "Troca completa: óleo novo + filtro novo")

# 14/12 19h00 pneus Crystone (só a parte da foto do story de 04/12, sem textos; sem cor de novo)
pn = corta(R + "2026-11/lote-2026-11-27/story_0412_1900_pneus.jpg", 0.0, 0.58, "pneu_c.jpg")
story_oferta(topo(pn, "pneu_t.jpg", dy=0), "PNEUS CRYSTONE", "R$ 199,90", "no pix", "Montagem grátis · chama no WhatsApp",
             o("story_1412_1900_pneus.jpg"), fy=0.0)
c = Image.open(o("story_1412_1900_pneus.jpg")); d = ImageDraw.Draw(c)
pill(d, SW / 2, 270, "VAI PEGAR A ESTRADA?", bc(46), GRAF, GOLD, padx=32, pady=14, center=True)
c.save(o("story_1412_1900_pneus.jpg"), quality=93)

# 15/12 11h50 Fiat Toro
p = corta(quadro(HOJE, 0.6, "toro.jpg"), 0.20, 0.64, "toro_c.jpg")
story_carro(topo(p, "toro_t.jpg", dy=250), "FIAT TORO", o("story_1512_1150_toro.jpg"), fy=0.0, rodape=None)
faixa_campanha(o("story_1512_1150_toro.jpg"))

# 15/12 17h00 dica rápida: óleo certo
story_close(topo(band(CRO, 10.5, "motul.jpg"), "motul_t.jpg", dy=230), o("story_1512_1700_dica_oleo_certo.jpg"), "DICA RÁPIDA DA STAR",
            "CADA CÂMBIO TEM O SEU ÓLEO.", "ÓLEO ERRADO NÃO É ECONOMIA.",
            "Manda o modelo do carro no WhatsApp")

# 16/12 11h50 Mercedes-Benz (Fernando na frente do Classe C; só a parte de cima, sem legenda e selos)
p = corta(quadro(MER, 4.0, "mer.jpg"), 0.0, 0.62, "mer_c.jpg")
story_carro(topo(p, "mer_t.jpg", dy=120), "MERCEDES-BENZ", o("story_1612_1150_mercedes.jpg"), fy=0.0, rodape=None)
faixa_campanha(o("story_1612_1150_mercedes.jpg"))

# 16/12 19h00 campanha "só até 31/12" (máquina com os Mobil)
p = corta(quadro(HOJE, 16.0, "maq.jpg"), 0.21, 0.62, "maq_c.jpg")
c = grad(Image.open(topo(p, "maq_t.jpg", dy=230)), top=520, top_a=200, bot=900, bot_a=250); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "SÓ ATÉ 31/12", bc(46), GRAF, GOLD, padx=32, pady=14, center=True)
ctext(d, SW, 1110, "TROCOU O ÓLEO DO CÂMBIO?", bc(92), WHITE)
ctext(d, SW, 1215, "GANHA A HIGIENIZAÇÃO", bc(84), GOLD)
ctext(d, SW, 1305, "DO AR-CONDICIONADO", bc(84), GOLD)
pill(d, SW / 2, 1415, "100% GRÁTIS", bc(56), WHITE, RED, padx=34, pady=12, center=True)
ctext(d, SW, 1515, "Agenda antes do fim do ano · em até 10x sem juros", mr(34), WHITE)
c.save(o("story_1612_1900_ar_gratis.jpg"), quality=93)

# 17/12 11h50 Honda Fit
p = corta(quadro(HOJE, 8.5, "fit.jpg"), 0.20, 0.64, "fit_c.jpg")
story_carro(topo(p, "fit_t.jpg", dy=250), "HONDA FIT", o("story_1712_1150_fit.jpg"), fy=0.0, rodape=None)
faixa_campanha(o("story_1712_1150_fit.jpg"))

# 17/12 17h00 10x sem juros
story_close(topo(band(CRO, 12.8, "funil.jpg"), "funil_t.jpg", dy=230), o("story_1712_1700_10x.jpg"), "TROCA COMPLETA DO ÓLEO DO CÂMBIO",
            "EM ATÉ 10X SEM JUROS.", "ÓLEO NOVO + FILTRO NOVO.",
            "Chama no WhatsApp e agenda")

ps = ["story_1312_1700_bastidor_borra.jpg", "story_1412_1900_pneus.jpg", "story_1512_1150_toro.jpg",
      "story_1512_1700_dica_oleo_certo.jpg", "story_1612_1150_mercedes.jpg", "story_1612_1900_ar_gratis.jpg",
      "story_1712_1150_fit.jpg", "story_1712_1700_10x.jpg"]
folha_previa([o(x) for x in ps], "/home/claude/w1012/previa_stories.jpg", larg=300)
print("ok")
