#!/usr/bin/env python3
"""Trend "My kind of Christmas tree" (dez/2026) para a Star: árvore de Natal desenhada em dourado
com fotos da Star nas bolas (carro no elevador, máquina, óleo, filtro novo, Fernando de gorro) e a
estrela no topo. Feed 1080x1350, 0 crédito (a foto do Fernando de gorro é a cena de IA já paga de
2026-11/fontes/trend_papai_noel/carta.jpg: marcar o post como feito com IA).
Uso: python3 trend_arvore_natal.py"""
import sys, os, math, random
REPO = os.path.expanduser("~/staroleo-instagram")
sys.path.insert(0, REPO + "/_codigo")
from star_lib import *
from PIL import Image, ImageDraw, ImageFilter

OUT = REPO + "/2026-12/trends/post_trend_arvore_natal.jpg"
W, H = 1080, 1350
F = REPO + "/2026-10/fontes/"
# (arquivo, centro x, centro y, raio no original, rótulo)
BOLAS = [
    (F + "cronos/foto_cronos_elevador_maquina.jpg", 975, 760, 640, "CARRO NO ELEVADOR"),
    (F + "renegade/foto_renegade_maquina.jpg", 610, 2020, 430, "MÁQUINA ESPECIALIZADA"),
    (F + "cronos/foto_carter_limpo_motul.jpg", 560, 2280, 330, "ÓLEO CERTO"),
    (F + "cronos/foto_filtro_novo_x_velho.jpg", 990, 1380, 780, "FILTRO NOVO"),
    (REPO + "/2026-11/fontes/trend_papai_noel/carta.jpg", 760, 860, 430, "QUEM ENTENDE DO ASSUNTO"),
]

def bola(path, cx, cy, r, d):
    im = carregar(path)
    im = im.crop((cx - r, cy - r, cx + r, cy + r)).resize((d, d), Image.LANCZOS)
    m = Image.new("L", (d * 4, d * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255)
    return im, m.resize((d, d), Image.LANCZOS)

def estrela(d, cx, cy, R, r, fill):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = R if i % 2 == 0 else r
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill)

c = Image.new("RGB", (W, H), GRAF); d = ImageDraw.Draw(c)
# brilhos de fundo
random.seed(7)
for _ in range(90):
    x, y = random.randint(0, W), random.randint(170, H - 170); s = random.choice([2, 2, 3, 4])
    d.ellipse((x, y, x + s, y + s), fill=(70, 62, 30))

# título
ctext(d, W, 34, "MINHA ÁRVORE DE NATAL", bc(84), WHITE)
ctext(d, W, 122, "versão câmbio automático", bcb(50), GOLD)

# árvore: 3 camadas em triângulo com contorno dourado
cx = W // 2
camadas = [(300, 600, 250), (480, 860, 380), (720, 1100, 490)]  # (topo, base, meia-largura)
glow = Image.new("RGB", (W, H), (0, 0, 0)); gd = ImageDraw.Draw(glow)
for top, base, hw in camadas:
    gd.polygon([(cx, top), (cx + hw, base), (cx - hw, base)], outline=GOLD, width=14)
c = Image.blend(c, Image.composite(glow.filter(ImageFilter.GaussianBlur(14)), c, glow.convert("L").point(lambda v: 255 if v else 0).filter(ImageFilter.GaussianBlur(14))), 0.55)
d = ImageDraw.Draw(c)
for top, base, hw in camadas:
    d.polygon([(cx, top), (cx + hw, base), (cx - hw, base)], fill=(24, 28, 22))
    d.line([(cx, top), (cx + hw, base), (cx - hw, base), (cx, top)], fill=GOLD, width=6, joint="curve")
# festão em pontinhos
for (top, base, hw), (y0, y1) in zip(camadas, [(420, 500), (650, 780), (880, 1040)]):
    for i in range(28):
        t = i / 27; x = cx - hw * 0.8 + t * hw * 1.6; y = y0 + (y1 - y0) * t
        d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=GOLD)
# estrela no topo
estrela(d, cx, 262, 78, 32, GOLD)

# bolas com fotos
pos = [(cx, 440, 176), (cx - 215, 690, 180), (cx + 215, 690, 180), (cx - 290, 955, 184), (cx + 290, 955, 184)]
ordem = [4, 0, 1, 2, 3]  # Fernando no topo
for (x, y, dm), k in zip(pos, ordem):
    path, ox, oy, r, rot = BOLAS[k]
    im, m = bola(path, ox, oy, r, dm)
    d.ellipse((x - dm // 2 - 9, y - dm // 2 - 9, x + dm // 2 + 9, y + dm // 2 + 9), fill=GOLD)
    d.rectangle((x - 16, y - dm // 2 - 30, x + 16, y - dm // 2 - 6), fill=GOLD)  # pino da bola
    c.paste(im, (x - dm // 2, y - dm // 2), m)
    f = bcb(30); tw = d.textlength(rot, font=f)
    yy = y + dm // 2 + 2
    d.rounded_rectangle((x - tw / 2 - 14, yy, x + tw / 2 + 14, yy + 42), 10, fill=GOLD)
    d.text((x - tw / 2, yy + 4), rot, font=f, fill=GRAF)

# presente embaixo (no lugar do tronco)
gx0, gx1, gy0, gy1 = cx - 180, cx + 180, 1092, 1172
d.rectangle((gx0, gy0, gx1, gy1), fill=(229, 57, 53))
d.rectangle((gx0 - 10, gy0 - 20, gx1 + 10, gy0 + 4), fill=GOLD)
d.ellipse((cx - 34, gy0 - 44, cx - 2, gy0 - 16), outline=GOLD, width=7); d.ellipse((cx + 2, gy0 - 44, cx + 34, gy0 - 16), outline=GOLD, width=7)
ctext(d, W, gy0 + 14, "ATÉ 10X SEM JUROS", bc(44), WHITE)

# rodapé
d.rectangle((0, H - 168, W, H), fill=(10, 10, 12))
ctext(d, W, H - 160, "Aqui na Star a gente resolve.", bc(50), WHITE)
logo(c, 170, 60, H - 92)
t = f"WHATSAPP {WA}"; f = bc(44); d.text((W - 60 - d.textlength(t, font=f), H - 98), t, font=f, fill=GOLD)
t = "Estr. dos Bandeirantes, 841"; f = mrs(26); d.text((W - 60 - d.textlength(t, font=f), H - 46), t, font=f, fill=MUTED)
os.makedirs(os.path.dirname(OUT), exist_ok=True); c.save(OUT, quality=93); print(OUT)
