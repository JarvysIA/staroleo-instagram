#!/usr/bin/env python3
"""Trend "Why would I deceive you?" (Startups/Chatfuel, nov-dez/2026) na versão Star: "Por que eu enganaria você?".
Reel 9:16 sem gravação: 1 cena de IA do Fernando no balcão com a mão no peito, cara de inocente (gemini-3.1-flash-image
9:16 2K, 918 créditos, editada de 2026-10/fontes/fernando_balcao.jpg; arquivo 2026-12/fontes/trend_enganar/inocente.jpg)
+ 3 "provas" em vídeo (faixa do meio, sem legenda, dos reels já publicados do Cronos, Creta e Renegade):
cárter/filtro sujo saindo, máquina especializada e óleo novo no visor. Fechamento "Aqui na Star a gente resolve." com
10x sem juros e WhatsApp (endereço sem o bairro). Trilha paga trend_feriado, -14 LUFS. Marcar no Buffer como feito com IA.
Uso: python3 trend_enganar.py"""
import os, sys, subprocess, math
REPO = os.path.expanduser("~/staroleo-instagram"); sys.path.insert(0, REPO + "/_codigo")
from star_lib import *
from PIL import Image, ImageDraw
T = "/tmp/trend_enganar"; os.makedirs(T + "/f", exist_ok=True); os.makedirs(T + "/c", exist_ok=True)
OUT = REPO + "/2026-12/trends/reel_trend_enganar.mp4"
AUD = REPO + "/_codigo/audio/trilha_trend_feriado.mp3"
FER = REPO + "/2026-12/fontes/trend_enganar/inocente.jpg"
C = REPO + "/2026-10/lote-2026-10-23/reel_cronos_ramone_v2.mp4"
K = REPO + "/2026-10/lote-2026-10-26/reel_creta_tampa_frontal.mp4"
R = REPO + "/2026-10/lote-2026-10-28/reel_renegade_preventiva.mp4"
W, H, FPS = 1080, 1920, 30
END_ADDR = "Estr. dos Bandeirantes, 841"
# (vídeo, início, rótulo, linha branca, linha dourada)
PROVAS = [(C, 0.0, "PROVA 1", "O QUE SAI DO SEU CÂMBIO,", "VOCÊ VÊ."),
          (K, 21.2, "PROVA 2", "TROCA COMPLETA", "NA MÁQUINA ESPECIALIZADA"),
          (R, 33.4, "PROVA 3", "ÓLEO NOVO ENTRANDO,", "NÍVEL CONFERIDO")]
A0, A1 = 0.0, 3.4            # abertura com o Fernando
PD = 2.2                     # duração de cada prova
P0 = A1; P1 = P0 + PD * len(PROVAS)
B1 = P1 + 1.9                # volta do Fernando
END = 3.4; TOT = B1 + END
NF = int(PD * FPS) + 2
for i, (src, t0, *_ ) in enumerate(PROVAS):
    if not os.path.exists(f"{T}/c/{i}_{NF:03d}.jpg"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-i", src, "-frames:v", str(NF),
                        "-vf", "crop=1080:787:0:480,fps=30", "-q:v", "2", f"{T}/c/{i}_%03d.jpg"], check=True)
BASE = cover(carregar(FER), int(W * 1.2), int(H * 1.2), fy=0.42, fx=0.5)
def ease(p): p = max(0, min(1, p)); return 1 - (1 - p) ** 3
def contorno(d, y, t, f, cor, a=255, sw=8):
    while d.textlength(t, font=f) > W - 80: f = bc(f.size - 4)
    w = d.textlength(t, font=f)
    d.text(((W - w) / 2, y), t, font=f, fill=cor + (a,), stroke_width=sw, stroke_fill=(17, 18, 20, a))
def fernando(z, dx=0):
    bw, bh = BASE.size; cw, ch = int(bw / z), int(bh / z)
    x0 = (bw - cw) // 2 + dx; y0 = int((bh - ch) * 0.4)
    return BASE.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BICUBIC)
def abertura(t):
    c = grad(fernando(1.0 + 0.05 * t / A1), top=520, top_a=215, bot=760, bot_a=225)
    d = ImageDraw.Draw(c, "RGBA")
    p = ease(t / 0.35)
    d.rounded_rectangle((70, 130, 330, 196), radius=14, fill=(229, 57, 53, int(235 * p)))
    d.text((200, 163), "CLIENTE:", font=bc(50), fill=WHITE + (int(255 * p),), anchor="mm")
    contorno(d, 215, "“VOCÊS TROCAM MESMO", bc(92), WHITE, int(255 * p))
    contorno(d, 318, "O FILTRO DO CÂMBIO?”", bc(92), WHITE, int(255 * p))
    q = ease((t - 1.0) / 0.3)
    if q > 0:
        s = 1.25 - 0.25 * q
        contorno(d, 1380, "POR QUE EU", bc(int(120 * s)), WHITE, int(255 * q), 9)
        contorno(d, 1510, "ENGANARIA VOCÊ?", bc(int(130 * s)), GOLD, int(255 * q), 9)
    d.text((W / 2, 1860), "@staroleo_rj", font=mrs(32), fill=(220, 221, 223, 220), anchor="mm")
    return c
def prova(i, t):
    _, _, rot, l1, l2 = PROVAS[i]
    k = min(NF, max(1, int(t * FPS) + 1))
    v = Image.open(f"{T}/c/{i}_{k:03d}.jpg").convert("RGB")
    c = Image.new("RGB", (W, H), GRAF); c.paste(v, (0, 560))
    d = ImageDraw.Draw(c, "RGBA")
    d.rectangle((0, 556, W, 560), fill=GOLD); d.rectangle((0, 1347, W, 1351), fill=GOLD)
    p = ease(t / 0.25)
    f = bc(int(96 * (1.2 - 0.2 * p))); tw = d.textlength(rot, font=f)
    d.rounded_rectangle(((W - tw) / 2 - 34, 300, (W + tw) / 2 + 34, 300 + f.size * 1.05), radius=18, fill=GOLD + (int(250 * p),))
    d.text((W / 2, 300 + f.size * 0.54), rot, font=f, fill=GRAF + (int(255 * p),), anchor="mm")
    d.text((W / 2, 230), "POR QUE EU ENGANARIA VOCÊ?", font=bcb(46), fill=MUTED, anchor="mm")
    p1 = ease((t - 0.2) / 0.3); p2 = ease((t - 0.45) / 0.3)
    if p1 > 0: contorno(d, 1420 - 16 * (1 - p1), l1, bc(84), WHITE, int(255 * p1))
    if p2 > 0: contorno(d, 1515 - 16 * (1 - p2), l2, bc(92), GOLD, int(255 * p2))
    d.text((W / 2, 1860), "@staroleo_rj", font=mrs(32), fill=(220, 221, 223, 220), anchor="mm")
    if t < 0.06: c = Image.blend(c, Image.new("RGB", (W, H), WHITE), 0.3)
    return c
def volta(t):
    c = grad(fernando(1.18 + 0.06 * t / (B1 - P1)), top=300, top_a=120, bot=760, bot_a=225)
    d = ImageDraw.Draw(c, "RGBA"); p = ease(t / 0.3)
    contorno(d, 1400, "VIU?", bc(int(150 * (1.2 - 0.2 * p))), WHITE, int(255 * p), 9)
    q = ease((t - 0.35) / 0.3)
    if q > 0: contorno(d, 1560, "NADA A ESCONDER.", bc(118), GOLD, int(255 * q), 9)
    d.text((W / 2, 1860), "@staroleo_rj", font=mrs(32), fill=(220, 221, 223, 220), anchor="mm")
    if t < 0.06: c = Image.blend(c, Image.new("RGB", (W, H), WHITE), 0.3)
    return c
def fechamento(t):
    c = Image.new("RGB", (W, H), GRAF); p = ease(t / 0.4)
    l = LOGO.resize((440, round(LOGO.height * 440 / LOGO.width)))
    c.paste(l, ((W - 440) // 2, 380), l); d = ImageDraw.Draw(c)
    ctext(d, W, 760, "AQUI NA STAR", bc(130), WHITE)
    ctext(d, W, 895, "A GENTE RESOLVE.", bc(130), GOLD)
    ctext(d, W, 1070, "Troca completa do óleo do câmbio", mr(44), WHITE)
    ctext(d, W, 1130, "em até 10x sem juros", mrs(48), GOLD)
    pill(d, W / 2, 1290, f"WHATSAPP  {WA}", bc(66), GRAF, GOLD, padx=38, pady=20, center=True)
    ctext(d, W, 1430, END_ADDR, mr(40), MUTED)
    if p < 1: c = Image.blend(Image.new("RGB", (W, H), GRAF), c, p)
    return c
def quadro(t):
    if t < A1: return abertura(t)
    if t < P1: i = int((t - P0) // PD); return prova(i, t - P0 - i * PD)
    if t < B1: return volta(t - P1)
    return fechamento(t - B1)
if __name__ == "__main__":
    n = round(TOT * FPS)
    for i in range(n):
        quadro(i / FPS).save(f"{T}/f/{i:04d}.png", compress_level=1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{T}/f/%04d.png", "-i", AUD,
        "-filter_complex", f"[1:a]atrim=0:{TOT},afade=t=in:d=0.2,afade=t=out:st={TOT-1.0}:d=1.0,loudnorm=I=-14:TP=-1.5:LRA=9[a]",
        "-map", "0:v", "-map", "[a]", "-t", f"{TOT:.2f}", "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "16",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", OUT], check=True)
    print("ok", OUT, round(TOT, 2))
