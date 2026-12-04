#!/usr/bin/env python3
"""Capas do Facebook da Star: perfil do Marketplace e perfil comum.

A foto de perfil redonda cobre o centro de baixo da capa, então nada importante fica ali:
o título vai na faixa de cima e os blocos de texto nos cantos de baixo.

Uso:  python3 _codigo/referencia/capa_marketplace.py
Gera: 2026-12/facebook/capa_marketplace.jpg            (subir no Facebook)
      2026-12/facebook/capa_marketplace_simulacao.jpg  (conferência com a foto de perfil por cima)
      2026-12/facebook/capa_perfil_facebook.jpg        (capa 16:9 do perfil comum, foto de perfil à esquerda)
      2026-12/facebook/capa_perfil_facebook_simulacao.jpg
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

# ---------------- Capa do PERFIL do Facebook (16:9, foto de perfil no canto de baixo, à esquerda) ----------------
# Medidas da tela do perfil no iPhone: capa 1320 x 742; anel da foto com centro em (318, 764) e raio 290;
# balão "Compartilhe uma nota" (só o dono vê) em x 36-428, y 414-589. No computador o Facebook mostra só a
# faixa do meio da capa (corta cerca de 17% em cima e embaixo), então o título fica nessa faixa.
PW, PH = 2048, 1152
PK = PW / 1320
PAV = (round(318 * PK), round(764 * PK), round(290 * PK))   # cx, cy, raio do anel

def capa_perfil():
    c = Image.new("RGB", (PW, PH), GRAF)
    px0 = 1090; pw = PW - px0
    foto = carregar(FOTO); esc = pw / foto.width; y0 = 455
    foto = foto.crop((0, y0, foto.width, y0 + round(PH / esc))).resize((pw, PH), Image.LANCZOS)
    foto = ImageEnhance.Brightness(foto).enhance(0.92)
    m = Image.new("L", (pw, PH), 0); dm = ImageDraw.Draw(m)
    for x in range(pw):
        t = min(1, max(0, (x - 140) / 560)); dm.line([(x, 0), (x, PH)], fill=int(255 * t ** 1.5))
    c.paste(foto, (px0, 0), m)
    c = grad(c, top=380, top_a=120, bot=700, bot_a=245, full=0.62)
    d = ImageDraw.Draw(c); d.rectangle((0, 0, PW, 12), fill=GOLD); X = 104

    # Em cima: logo novo + linha de apoio
    LY = 46; lh = logo_novo(c, 290, X - 6, LY)
    d.text((X + 290 + 36, LY + lh / 2 - 48), "Especialistas em câmbio automático", font=mr(42), fill=WHITE)
    d.text((X + 290 + 36, LY + lh / 2 + 6), "Estr. dos Bandeirantes, 841 · Taquara", font=mrs(40), fill=MUTED)
    # Título na faixa do meio (aparece no celular e no computador)
    y = LY + lh - 4
    d.text((X, y), "TROCA DE ÓLEO DO", font=bc(164), fill=WHITE)
    d.text((X, y + 148), "CÂMBIO AUTOMÁTICO", font=bc(194), fill=GOLD)

    # Embaixo, à direita (a foto de perfil ocupa o canto esquerdo)
    x = 1150; y = 628; f = bcb(58)
    for t in ("IMPORTADOS E NACIONAIS", "TROCA COMPLETA NA MÁQUINA", "ATÉ 10X SEM JUROS"):
        check(d, x, y, t, f); y += 74
    y += 22; y = pill(d, x, y, "TAMBÉM NA STAR", bc(42), GRAF, GOLD, padx=22, pady=11) + 12
    f = bcb(47)
    for t in ("ÓLEO E FILTROS · PNEUS · FREIOS", "SUSPENSÃO · ALINHAMENTO", "SCANNER · LEVA E TRAZ"):
        d.text((x, y), t, font=f, fill=WHITE); y += 58
    out = os.path.join(SAIDA, "capa_perfil_facebook.jpg"); c.save(out, quality=95, subsampling=0); return out

def simulacao_perfil(capa_path, perfil_path):
    """Capa do perfil com a foto de perfil, o balão de nota e o botão de câmera por cima, como no app."""
    cx, cy, R = PAV; fundo = Image.new("RGB", (PW, cy + R + 50), WHITE)
    fundo.paste(Image.open(capa_path).convert("RGB"), (0, 0)); d = ImageDraw.Draw(fundo)
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=WHITE)
    d.ellipse((cx - R + 18, cy - R + 18, cx + R - 18, cy + R - 18), outline=(160, 162, 170), width=14)
    r = round(247 * PK); av = Image.open(perfil_path).convert("RGB").resize((2 * r, 2 * r), Image.LANCZOS)
    mk = Image.new("L", (2 * r, 2 * r), 0); ImageDraw.Draw(mk).ellipse((0, 0, 2 * r, 2 * r), fill=255)
    fundo.paste(av, (cx - r, cy - r), mk)
    b = [round(v * PK) for v in (36, 414, 428, 589)]; d.rounded_rectangle(b, radius=70, fill=WHITE)
    ft = mrs(52)
    for i, t in enumerate(("Compartilhe uma", "nota...")):
        d.text(((b[0] + b[2]) / 2 - d.textlength(t, font=ft) / 2, b[1] + 62 + i * 68), t, font=ft, fill=(110, 112, 118))
    k = [round(v * PK) for v in (1178, 599, 1285, 706)]; d.ellipse(k, fill=(228, 230, 235), outline=WHITE, width=5)
    out = os.path.join(SAIDA, "capa_perfil_facebook_simulacao.jpg"); fundo.save(out, quality=90); return out

if __name__ == "__main__":
    a = capa(); p = perfil(); s = simulacao(a, p); b = capa_perfil(); s2 = simulacao_perfil(b, p)
    print(a, p, s, b, s2, sep="\n")
