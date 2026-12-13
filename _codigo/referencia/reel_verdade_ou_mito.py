#!/usr/bin/env python3
"""Reel "Verdade ou mito? Câmbio automático" (produção diária de 12/12/2026, na nuvem SEM o notebook).
Feed de sábado 19/12 07h10. Sem gravação e sem crédito novo: reaproveita as cenas de IA do Fernando no balcão já pagas
(2026-12/fontes/trend_enganar/inocente.jpg na abertura; 2026-11/fontes/trend_nao_sim/nao.jpg = MITO, sim.jpg = VERDADE).
4 perguntas: óleo pra vida toda (MITO) · tranco pode ser o óleo (VERDADE) · trocar só o óleo e deixar o filtro (MITO) ·
parcelar (VERDADE, até 10x sem juros). Fechamento "Aqui na Star a gente resolve." + campanha do ar (até 31/12) +
WhatsApp + endereço sem o bairro. Trilha paga trend_feriado, -14 LUFS, bt709. Marcar no Buffer como feito com IA.
Uso: python3 reel_verdade_ou_mito.py"""
import os, sys, subprocess, math
REPO = os.path.expanduser("~/staroleo-instagram"); sys.path.insert(0, REPO + "/_codigo")
from star_lib import *
from PIL import Image, ImageDraw
T = "/tmp/reel_vom"; os.makedirs(T + "/f", exist_ok=True)
OUT = REPO + "/2026-12/lote-2026-12-12/reel_verdade_ou_mito.mp4"
AUD = REPO + "/_codigo/audio/trilha_trend_feriado.mp3"
INO = REPO + "/2026-12/fontes/trend_enganar/inocente.jpg"
NAO = REPO + "/2026-11/fontes/trend_nao_sim/nao.jpg"
SIM = REPO + "/2026-11/fontes/trend_nao_sim/sim.jpg"
W, H, FPS = 1080, 1920, 30
RED = (229, 57, 53)
END_ADDR = "Estr. dos Bandeirantes, 841"
A1 = 2.2      # abertura
QD = 3.6      # cada pergunta
# (foto, rótulo, cor, pergunta linha1, pergunta linha2, resposta branca, resposta dourada)
PERG = [
 (NAO, "MITO", RED, "ÓLEO DO CÂMBIO", "É PRA VIDA TODA?", "O ÓLEO VENCE", "E VIRA BORRA."),
 (SIM, "VERDADE", GOLD, "TRANCO NA TROCA DE MARCHA", "PODE SER O ÓLEO?", "ÓLEO VELHO DÁ TRANCO", "E DEMORA PRA ENGATAR."),
 (NAO, "MITO", RED, "TROCAR SÓ O ÓLEO", "E DEIXAR O FILTRO?", "FILTRO VELHO", "SUJA O ÓLEO NOVO."),
 (SIM, "VERDADE", GOLD, "DÁ PRA PARCELAR", "A TROCA?", "EM ATÉ 10X", "SEM JUROS."),
]
Q1 = A1 + QD * len(PERG)
END = 3.6; TOT = Q1 + END
CACHE = {}
def base(p):
    if p not in CACHE: CACHE[p] = cover(abrir(p), int(W * 1.3), int(H * 1.3), fy=0.38)
    return CACHE[p]
def ease(p): p = max(0, min(1, p)); return 1 - (1 - p) ** 3
def contorno(d, y, t, f, cor, a=255):
    while d.textlength(t, font=f) > W - 90: f = bc(f.size - 4)
    w = d.textlength(t, font=f)
    d.text(((W - w) / 2, y), t, font=f, fill=cor + (a,), stroke_width=8, stroke_fill=(17, 18, 20, a))
def zoom(p, z, dx=0):
    b = base(p); bw, bh = b.size; cw, ch = int(bw / z), int(bh / z)
    x0 = max(0, min(bw - cw, (bw - cw) // 2 + dx)); y0 = (bh - ch) // 2
    return b.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BICUBIC)
def abertura(t):
    c = grad(zoom(INO, 1.0 + 0.05 * t / A1), top=420, top_a=170, bot=900, bot_a=240)
    d = ImageDraw.Draw(c, "RGBA"); p1 = ease(t / 0.3); p2 = ease((t - 0.35) / 0.3)
    pill(d, W / 2, 250, "CÂMBIO AUTOMÁTICO", bc(54), GRAF, GOLD, padx=34, pady=14, center=True)
    if p1 > 0: contorno(d, 1240 - 20 * (1 - p1), "VERDADE", bc(190), WHITE, int(255 * p1))
    if p2 > 0: contorno(d, 1440 - 20 * (1 - p2), "OU MITO?", bc(190), GOLD, int(255 * p2))
    d.text((W / 2, 1860), "@staroleo_rj", font=mrs(32), fill=(220, 221, 223, 220), anchor="mm")
    return c
def pergunta(i, t):
    foto, rot, cor, q1, q2, r1, r2 = PERG[i]
    tremer = rot == "MITO" and 1.0 <= t < 1.8
    dx = int(24 * math.sin((t - 1.0) * 2 * math.pi * 3.2) * (1 - (t - 1.0) / 0.8)) if tremer else 0
    c = grad(zoom(foto, 1.04 + 0.08 * t / QD, dx), top=620, top_a=215, bot=820, bot_a=235)
    d = ImageDraw.Draw(c, "RGBA")
    pill(d, W / 2, 250, f"{i + 1}/{len(PERG)}", bc(46), GRAF, GOLD, padx=28, pady=10, center=True)
    pq = ease(t / 0.25)
    contorno(d, 340 - 16 * (1 - pq), q1, bc(96), WHITE, int(255 * pq))
    contorno(d, 450 - 16 * (1 - pq), q2, bc(96), WHITE, int(255 * pq))
    p0 = ease((t - 1.0) / 0.2); p1 = ease((t - 1.35) / 0.3); p2 = ease((t - 1.65) / 0.3)
    if p0 > 0:
        f = bc(int(200 * (1.25 - 0.25 * p0))); tw = d.textlength(rot, font=f)
        d.rounded_rectangle(((W - tw) / 2 - 40, 1180, (W + tw) / 2 + 40, 1180 + f.size * 1.02), radius=22,
                            fill=cor + (int(240 * p0),))
        d.text((W / 2, 1180 + f.size * 0.52), rot, font=f, fill=(GRAF if cor == GOLD else WHITE) + (int(255 * p0),), anchor="mm")
    if p1 > 0: contorno(d, 1470 - 18 * (1 - p1), r1, bc(96), WHITE, int(255 * p1))
    if p2 > 0: contorno(d, 1580 - 18 * (1 - p2), r2, bc(104), GOLD, int(255 * p2))
    d.text((W / 2, 1860), "@staroleo_rj", font=mrs(32), fill=(220, 221, 223, 220), anchor="mm")
    if t < 0.07: c = Image.blend(c, Image.new("RGB", (W, H), WHITE), 0.3)
    if 1.0 <= t < 1.06: c = Image.blend(c, Image.new("RGB", (W, H), WHITE), 0.25)
    return c
def fechamento(t):
    c = Image.new("RGB", (W, H), GRAF); p = ease(t / 0.4)
    l = LOGO.resize((440, round(LOGO.height * 440 / LOGO.width)))
    c.paste(l, ((W - 440) // 2, 330), l); d = ImageDraw.Draw(c)
    ctext(d, W, 700, "AQUI NA STAR", bc(130), WHITE)
    ctext(d, W, 835, "A GENTE RESOLVE.", bc(130), GOLD)
    ctext(d, W, 1010, "Troca completa do óleo do câmbio", mr(44), WHITE)
    ctext(d, W, 1070, "em até 10x sem juros", mrs(48), GOLD)
    d.rectangle((90, 1170, W - 90, 1290), fill=(30, 31, 34)); d.rectangle((90, 1170, W - 90, 1175), fill=GOLD)
    ctext(d, W, 1188, "DEZEMBRO: HIGIENIZAÇÃO DO AR GRÁTIS", bc(46), GOLD)
    ctext(d, W, 1242, "na troca do óleo do câmbio · até 31/12", mr(30), WHITE)
    pill(d, W / 2, 1400, f"WHATSAPP  {WA}", bc(66), GRAF, GOLD, padx=38, pady=20, center=True)
    ctext(d, W, 1540, END_ADDR, mr(40), MUTED)
    if p < 1: c = Image.blend(Image.new("RGB", (W, H), GRAF), c, p)
    return c
def quadro(t):
    if t < A1: return abertura(t)
    if t < Q1: i = int((t - A1) // QD); return pergunta(i, t - A1 - i * QD)
    return fechamento(t - Q1)
if __name__ == "__main__":
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    n = round(TOT * FPS)
    for i in range(n):
        quadro(i / FPS).save(f"{T}/f/{i:04d}.png", compress_level=1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{T}/f/%04d.png", "-i", AUD,
        "-filter_complex", f"[1:a]atrim=0:{TOT},afade=t=in:d=0.2,afade=t=out:st={TOT-1.0}:d=1.0,loudnorm=I=-14:TP=-1.5:LRA=9[a]",
        "-map", "0:v", "-map", "[a]", "-t", f"{TOT:.2f}", "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", OUT], check=True)
    print("ok", OUT, round(TOT, 2))
