#!/usr/bin/env python3
"""Capa do perfil do Marketplace (Facebook) da Star.

A foto de perfil redonda cobre o centro de baixo da capa, então nada importante fica ali:
o título vai na faixa de cima e os blocos de texto nos cantos de baixo.

Uso:  python3 _codigo/referencia/capa_marketplace.py
Gera: 2026-12/facebook/capa_marketplace.jpg            (subir no Facebook)
      2026-12/facebook/capa_marketplace_simulacao.jpg  (conferência com a foto de perfil por cima)
      2026-12/facebook/perfil_logo_novo.jpg            (foto de perfil com o logo novo, sem WhatsApp)
      2026-12/facebook/perfil_logo_novo_previa_redonda.jpg  (conferência do corte em círculo)
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from star_lib import *

RAIZ = os.path.abspath(os.path.join(AQUI, ".."))
SAIDA = os.path.join(RAIZ, "2026-12", "facebook"); os.makedirs(SAIDA, exist_ok=True)
LOGO_NOVO = Image.open(os.path.join(AQUI, "logo_novo.png")).convert("RGBA")   # sem o WhatsApp
FOTO = os.path.join(RAIZ, "site", "cambio", "bmw_x2_elevador.jpg")

# Proporção da capa na tela "Editar perfil do Marketplace" (iPhone): 1224 x 587
W, H = 2448, 1174
# Foto de perfil na mesma tela: círculo no centro, 410 de diâmetro em 1224 de largura, topo em 313 de 587
AV_R = round(410 / 1224 * W / 2); AV_CX = W // 2; AV_CY = round(313 / 587 * H) + AV_R
MX = 132   # margem lateral

def logo_novo(c, w, x, y):
    l = LOGO_NOVO.resize((w, round(LOGO_NOVO.height * w / LOGO_NOVO.width)), Image.LANCZOS)
    c.paste(l, (int(x), int(y)), l); return l.height

def check(d, x, y, t, f, cor=WHITE):
    """Linha com marcador dourado."""
    b = f.getbbox("X"); h = b[3] - b[1]; cy = y + b[1] + h / 2; s = h * 0.36
    d.line([(x, cy), (x + s * 0.8, cy + s * 0.8), (x + s * 2.2, cy - s * 0.9)], fill=GOLD, width=max(8, int(h * 0.2)), joint="curve")
    tx = x + s * 2.2 + 26; d.text((tx, y), t, font=f, fill=cor); return tx

def capa():
    c = Image.new("RGB", (W, H), GRAF)
    # Foto real da oficina à direita, sumindo para o grafite à esquerda e embaixo
    px0 = 1290; pw = W - px0
    foto = carregar(FOTO)
    esc = pw / foto.width; corte_h = round(H / esc); y0 = 470
    foto = foto.crop((0, y0, foto.width, y0 + corte_h)).resize((pw, H), Image.LANCZOS)
    foto = ImageEnhance.Brightness(foto).enhance(0.92)
    m = Image.new("L", (pw, H), 0); dm = ImageDraw.Draw(m)
    for x in range(pw):
        t = min(1, max(0, (x - 40) / 520)); dm.line([(x, 0), (x, H)], fill=int(255 * t ** 1.5))
    c.paste(foto, (px0, 0), m)
    c = grad(c, top=420, top_a=120, bot=640, bot_a=240, full=0.7)
    d = ImageDraw.Draw(c)
    d.rectangle((0, 0, W, 14), fill=GOLD)

    # Faixa de cima: logo novo + título (livre da foto de perfil)
    LY = 50; lh = logo_novo(c, 330, MX - 6, LY)
    f = mrs(44); t1 = "Especialistas em câmbio automático"
    d.text((MX + 330 + 44, LY + lh / 2 - 52), t1, font=mr(46), fill=WHITE)
    d.text((MX + 330 + 44, LY + lh / 2 + 8), "Taquara · Rio de Janeiro", font=f, fill=MUTED)
    y = LY + lh + 2
    d.text((MX, y), "TROCA DE ÓLEO DO", font=bc(168), fill=WHITE)
    d.text((MX, y + 152), "CÂMBIO AUTOMÁTICO", font=bc(198), fill=GOLD)

    # Canto de baixo, esquerda
    f = bcb(66); y = 664
    for t, t2 in (("IMPORTADOS E NACIONAIS", None), ("TROCA COMPLETA", "NA MÁQUINA"), ("ATÉ 10X SEM JUROS", None)):
        tx = check(d, MX, y, t, f); y += 90
        if t2: d.text((tx, y - 22), t2, font=f, fill=WHITE); y += 68
    d.text((MX, 1040), "Estr. dos Bandeirantes, 841", font=mr(46), fill=MUTED)

    # Canto de baixo, direita
    x = 1716; y = 664
    pill(d, x, y, "TAMBÉM NA STAR", bc(50), GRAF, GOLD, padx=26, pady=14)
    y += 104; f = bcb(62)
    for t in ("ÓLEO E FILTROS · PNEUS", "FREIOS · SUSPENSÃO", "ALINHAMENTO · SCANNER", "LEVA E TRAZ"):
        d.text((x, y), t, font=f, fill=WHITE); y += 76
    out = os.path.join(SAIDA, "capa_marketplace.jpg"); c.save(out, quality=95, subsampling=0); return out

def perfil():
    """Foto de perfil quadrada com o logo novo, sem o WhatsApp. O Facebook corta em círculo:
    o logo fica todo dentro do círculo, com folga para a borda branca."""
    S = 1080; c = Image.new("RGB", (S, S), (0, 0, 0)); w = 840
    h = round(LOGO_NOVO.height * w / LOGO_NOVO.width); logo_novo(c, w, (S - w) // 2, (S - h) // 2 - 8)
    out = os.path.join(SAIDA, "perfil_logo_novo.jpg"); c.save(out, quality=95, subsampling=0)
    # prévia redonda, só para conferir o corte
    m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).ellipse((0, 0, S, S), fill=255)
    pv = Image.new("RGB", (S + 80, S + 80), WHITE); pv.paste(c, (40, 40), m)
    pv.save(os.path.join(SAIDA, "perfil_logo_novo_previa_redonda.jpg"), quality=90); return out

def simulacao(capa_path, perfil_path):
    """Capa com a foto de perfil por cima, como na tela do Marketplace, para conferir que nada fica tampado."""
    c = Image.open(capa_path).convert("RGB"); borda = round(AV_R * 0.055)
    fundo = Image.new("RGB", (W, AV_CY + AV_R + 60), WHITE); fundo.paste(c, (0, 0))
    m = Image.new("L", (W, H), 0)   # cantos arredondados da capa, como no app
    ImageDraw.Draw(m).rounded_rectangle((0, 0, W, H), radius=44, fill=255)
    fundo = Image.composite(fundo, Image.new("RGB", fundo.size, WHITE), _mask_full(m, fundo.size))
    d = ImageDraw.Draw(fundo)
    d.ellipse((AV_CX - AV_R, AV_CY - AV_R, AV_CX + AV_R, AV_CY + AV_R), fill=WHITE)
    r = AV_R - borda; av = Image.open(perfil_path).convert("RGB").resize((2 * r, 2 * r), Image.LANCZOS)
    mk = Image.new("L", (2 * r, 2 * r), 0); ImageDraw.Draw(mk).ellipse((0, 0, 2 * r, 2 * r), fill=255)
    fundo.paste(av, (AV_CX - r, AV_CY - r), mk)
    out = os.path.join(SAIDA, "capa_marketplace_simulacao.jpg"); fundo.save(out, quality=90); return out

def _mask_full(m, size):
    full = Image.new("L", size, 255); full.paste(m, (0, 0)); return full

if __name__ == "__main__":
    a = capa(); p = perfil(); s = simulacao(a, p); print(a, p, s, sep="\n")
