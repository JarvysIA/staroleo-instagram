#!/usr/bin/env python3
"""Trend "2026 Wrapped" (New Engen, dez/2026: carrossel no estilo retrospectiva do Spotify, sem áudio) na versão Star:
"STAR WRAPPED 2026". Carrossel 1080x1350, 6 slides, 0 crédito, sem gravação, SEM NÚMERO INVENTADO (só categorias):
capa; SERVIÇO DO ANO troca completa (foto da Renegade com a máquina); VILÃO DO ANO o óleo vencido (filtro sujo, faixa limpa do
reel do Cronos); DUPLA DO ANO filtro velho x novo (foto do Cronos); MARCAS QUE PASSARAM NO NOSSO ELEVADOR (só marcas
que de fato saíram nos stories/reels de 2026); CTA "E o seu Wrapped do câmbio?" com a campanha de dezembro
(higienização do ar grátis na troca do óleo do câmbio até 31/12), 10x sem juros, WhatsApp e endereço sem o bairro.
Uso: python3 trend_wrapped_2026.py"""
import os, sys, subprocess
REPO = os.path.expanduser("~/staroleo-instagram"); sys.path.insert(0, REPO + "/_codigo")
from star_lib import *
from PIL import Image, ImageDraw, ImageFilter
O = REPO + "/2026-12/trends/"; T = "/tmp/trend_wrapped"; os.makedirs(T, exist_ok=True); os.makedirs(O, exist_ok=True)
W, H = 1080, 1350
F = REPO + "/2026-10/fontes/"
C = REPO + "/2026-10/lote-2026-10-23/reel_cronos_ramone_v2.mp4"
END_ADDR = "Estr. dos Bandeirantes, 841"
N = 6
MARCAS = ["AUDI", "BMW", "CHEVROLET", "CITROËN", "FIAT", "FORD", "HONDA", "HYUNDAI", "JAGUAR", "JEEP",
          "MERCEDES-BENZ", "MITSUBISHI", "NISSAN", "PEUGEOT", "RENAULT", "SUBARU", "TOYOTA", "VOLKSWAGEN"]

def quadro_video(src, t, nome):
    p = f"{T}/{nome}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1",
                    "-vf", "crop=1080:787:0:480", p], check=True)
    return Image.open(p).convert("RGB")

def fundo(seed):
    """Grafite com formas douradas grandes, no espírito do Wrapped (cores da marca)."""
    c = Image.new("RGB", (W, H), GRAF)
    m = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    formas = [[(-260, -300, 520, 480), (700, 980, 1500, 1780)],
              [(640, -380, 1460, 440), (-420, 1000, 380, 1800)],
              [(-300, 900, 500, 1700), (760, -260, 1400, 380)]][seed % 3]
    for (x0, y0, x1, y1) in formas:
        d.ellipse((x0, y0, x1, y1), fill=GOLD + (255,))
        d.ellipse((x0 + 70, y0 + 70, x1 - 70, y1 - 70), fill=GRAF + (255,))
        d.ellipse((x0 + 120, y0 + 120, x1 - 120, y1 - 120), fill=GOLD + (60,))
    a = m.getchannel("A").point(lambda v: int(v * 0.28)); m.putalpha(a)
    c.paste(m, (0, 0), m)
    return c

def topo(c, n):
    d = ImageDraw.Draw(c)
    d.text((60, 56), "STAR WRAPPED 2026", font=bc(40), fill=WHITE)
    t = f"{n:02d}/{N:02d}"; d.text((W - 60 - d.textlength(t, font=bc(40)), 56), t, font=bc(40), fill=GOLD)
    # barrinhas de progresso, como nos stories do Wrapped
    seg = (W - 120 - 10 * (N - 1)) / N
    for i in range(N):
        x = 60 + i * (seg + 10)
        d.rounded_rectangle((x, 30, x + seg, 38), radius=4, fill=GOLD if i < n else (70, 72, 76))

def rodape(c):
    l = LOGO.resize((150, round(LOGO.height * 150 / LOGO.width))); c.paste(l, ((W - 150) // 2, H - 92), l)

def foto_card(c, im, box, raio=36):
    x0, y0, x1, y1 = box
    ph = cover(im, x1 - x0, y1 - y0)
    m = Image.new("L", ph.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, ph.width, ph.height), radius=raio, fill=255)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0 + 14, y0 + 18, x1 + 14, y1 + 18), radius=raio, fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(14)); c.paste(sh, (0, 0), sh)
    ImageDraw.Draw(c).rounded_rectangle((x0 - 6, y0 - 6, x1 + 6, y1 + 6), radius=raio + 6, fill=GOLD)
    c.paste(ph, (x0, y0), m)

def linhas(d, y, itens):
    for t, f, cor in itens:
        while d.textlength(t, font=f) > W - 110: f = bc(f.size - 3)
        ctext(d, W, y, t, f, cor); y += int(f.size * 1.02)
    return y

def capa():
    c = fundo(0); d = ImageDraw.Draw(c)
    pill(d, W / 2, 250, "RETROSPECTIVA", bc(48), GRAF, GOLD, padx=30, pady=12, center=True)
    y = 360
    ctext(d, W, y, "STAR", bc(250), WHITE); y += 240
    ctext(d, W, y, "WRAPPED", bc(200), GOLD); y += 200
    ctext(d, W, y, "2026", bc(200), WHITE); y += 250
    ctext(d, W, y, "O nosso ano em câmbio automático", mr(40), (230, 231, 233)); y += 70
    t = "ARRASTA PRO LADO"; f = bc(46); tw = d.textlength(t, font=f); x0 = (W - tw - 50) / 2
    d.text((x0, y), t, font=f, fill=GOLD); xa = x0 + tw + 18
    d.polygon([(xa, y + 12), (xa, y + 44), (xa + 26, y + 28)], fill=GOLD)
    rodape(c); return c

def categoria(n, seed, rotulo, t1, t2, im, apoio):
    c = fundo(seed); topo(c, n); d = ImageDraw.Draw(c)
    pill(d, W / 2, 120, rotulo, bc(52), GRAF, GOLD, padx=32, pady=12, center=True)
    y = linhas(d, 210, [(t1, bc(104), WHITE), (t2, bc(104), GOLD)])
    foto_card(c, im, (110, y + 30, W - 110, H - 230))
    d = ImageDraw.Draw(c)
    ctext(d, W, H - 190, apoio, mr(36), (230, 231, 233))
    rodape(c); return c

def marcas():
    c = fundo(2); topo(c, 5); d = ImageDraw.Draw(c)
    pill(d, W / 2, 120, "PASSARAM NO NOSSO ELEVADOR", bc(52), GRAF, GOLD, padx=32, pady=12, center=True)
    y = linhas(d, 215, [("AS MARCAS", bc(110), WHITE), ("DO ANO", bc(110), GOLD)]) + 40
    f = bc(50); gap = 18; x = 60; linha = []; linhas_ = []
    for m in MARCAS:
        w = d.textlength(m, font=f) + 56
        if x + w > W - 60 and linha: linhas_.append(linha); linha = []; x = 60
        linha.append((m, w)); x += w + gap
    linhas_.append(linha)
    for ln in linhas_:
        tot = sum(w for _, w in ln) + gap * (len(ln) - 1); x = (W - tot) / 2
        for m, w in ln:
            d.rounded_rectangle((x, y, x + w, y + 78), radius=39, fill=(28, 29, 32), outline=GOLD, width=3)
            d.text((x + w / 2, y + 40), m, font=f, fill=WHITE, anchor="mm"); x += w + gap
        y += 78 + gap
    y += 30
    ctext(d, W, y, "Nacionais e importados.", bc(64), GOLD); y += 74
    ctext(d, W, y, "Algumas das marcas que vieram trocar o óleo do câmbio aqui.", mr(30), (210, 211, 213))
    rodape(c); return c

def cta():
    c = fundo(1); topo(c, 6); d = ImageDraw.Draw(c)
    y = 140
    ctext(d, W, y, "E O SEU WRAPPED", bc(120), WHITE); y += 118
    ctext(d, W, y, "DO CÂMBIO?", bc(120), GOLD); y += 170
    d.rounded_rectangle((90, y, W - 90, y + 190), radius=26, fill=(28, 29, 32), outline=GOLD, width=4)
    ctext(d, W, y + 26, "Última troca do óleo do câmbio:", mr(38), (225, 226, 228))
    ctext(d, W, y + 82, "? ? ? ? ?", bc(90), GOLD); y += 240
    ctext(d, W, y, "Não lembra? Chama a Star.", bc(72), WHITE); y += 110
    d.rounded_rectangle((90, y, W - 90, y + 150), radius=22, fill=GOLD)
    ctext(d, W, y + 18, "SÓ EM DEZEMBRO", bc(46), GRAF)
    ctext(d, W, y + 68, "Trocou o óleo do câmbio, ganha a higienização do ar", mr(30), GRAF)
    ctext(d, W, y + 106, "até 31/12 · em até 10x sem juros", mr(30), GRAF); y += 190
    ctext(d, W, y, "Aqui na Star a gente resolve.", bc(62), WHITE); y += 90
    pill(d, W / 2, y, f"WHATSAPP  {WA}", bc(58), GRAF, GOLD, padx=36, pady=16, center=True); y += 110
    ctext(d, W, y, END_ADDR, mr(34), MUTED)
    return c

if __name__ == "__main__":
    reneg = carregar(F + "renegade/foto_renegade_maquina.jpg").crop((0, 250, 1932, 2400))
    filtro = carregar(F + "cronos/foto_filtro_novo_x_velho.jpg").crop((0, 300, 1932, 2300))
    borra = quadro_video(C, 0.8, "borra")
    pecas = [capa(),
             categoria(2, 1, "SERVIÇO DO ANO", "TROCA COMPLETA", "DO ÓLEO DO CÂMBIO", reneg,
                       "Cárter desce, filtro novo e óleo novo na máquina."),
             categoria(3, 2, "VILÃO DO ANO", "O ÓLEO", "VENCIDO", borra,
                       "Olha como sai o filtro quando o óleo passa do prazo."),
             categoria(4, 0, "DUPLA DO ANO", "FILTRO NOVO", "x FILTRO VELHO", filtro,
                       "O velho sai. Na troca completa, sempre."),
             marcas(), cta()]
    for i, p in enumerate(pecas, 1): p.save(O + f"wrapped_{i:02d}.jpg", quality=93)
    folha_previa([O + f"wrapped_{i:02d}.jpg" for i in range(1, N + 1)], T + "/previa.jpg")
    print("ok")
