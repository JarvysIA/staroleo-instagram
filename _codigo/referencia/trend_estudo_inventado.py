#!/usr/bin/env python3
"""Trend "A study I just made up" (New Engen, 11/12/2026: "People who ___ are ___ according to a study I just made up"
sobre um clipe de serviço) na versão Star: "Segundo um estudo que eu acabei de inventar". Reel 9:16, 0 crédito, sem
gravação, sem cena de IA. 3 "estudos" de brincadeira (sem número nenhum) sobre closes de serviço já publicados
(VW do reel "cortes no ritmo" de 27/11, sem texto até 11,6 s; Mobil no funil do Peugeot 2008 de 08/12, faixa limpa),
depois o card "AGORA, SEM INVENTAR NADA" com o que é real (troca completa com filtro novo, máquina, 10x sem juros,
higienização do ar grátis em dezembro) e o fechamento "Aqui na Star a gente resolve." + WhatsApp + endereço sem o bairro.
Trilha paga trend_feriado, -14 LUFS, bt709. Uso: python3 trend_estudo_inventado.py"""
import os, sys, subprocess
REPO = os.path.expanduser("~/staroleo-instagram"); sys.path.insert(0, REPO + "/_codigo")
from star_lib import *
from PIL import Image, ImageDraw, ImageFilter
T = "/tmp/trend_estudo"; os.makedirs(T + "/f", exist_ok=True); os.makedirs(T + "/c", exist_ok=True)
OUT = REPO + "/2026-12/trends/reel_trend_estudo_inventado.mp4"
AUD = REPO + "/_codigo/audio/trilha_trend_feriado.mp3"
VW = REPO + "/2026-11/lote-2026-11-27/reel_cortes_cambio_tokyo_sem_audio.mp4"
CR = REPO + "/2026-10/lote-2026-10-23/reel_cronos_ramone_v2.mp4"
CRB = "crop=1080:768:0:538,setpts=1.3*PTS,scale=1188:845,crop=1080:845:54:0"   # faixa limpa do Cronos, mais lenta
P08 = REPO + "/2026-12/lote-2026-12-08/reel_peugeot2008_ja_passou_voz.mp4"
W, H, FPS = 1080, 1920, 30
END_ADDR = "Estr. dos Bandeirantes, 841"
FULL = "scale=1242:2208,crop=1080:1920:81:260"                       # zoom leve: tira o @ do canto
BAND = "crop=1080:883:0:384,scale=1188:971,crop=1080:971:54:0"        # faixa limpa 20% a 66% do Peugeot
# (vídeo, início, filtro, modo, frase branca, frase dourada)
ESTUDOS = [(VW, 1.0, FULL, "full", ["QUEM TROCA O ÓLEO DO CÂMBIO", "ANTES DE VIAJAR"], ["CANTA MAIS ALTO NO CARRO."]),
           (CR, 0.0, CRB, "band", ["QUEM VÊ O ÓLEO VELHO", "QUE SAI DO CÂMBIO"], ["NUNCA MAIS DEIXA", "PRA DEPOIS."]),
           (P08, 7.4, BAND, "band", ["CÂMBIO COM ÓLEO NOVO", "FICA DE BOM HUMOR"], ["ATÉ NO ENGARRAFAMENTO."])]
A1 = 2.4                 # abertura
ED = 3.0                 # cada estudo
E1 = A1 + ED * len(ESTUDOS)
R1 = E1 + 3.4            # sem inventar nada
END = 3.6; TOT = R1 + END
NF = int(ED * FPS) + 2
for i, (src, t0, vf, *_ ) in enumerate(ESTUDOS):
    if not os.path.exists(f"{T}/c/{i}_{NF:03d}.jpg"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-i", src, "-frames:v", str(NF),
                        "-vf", vf + ",fps=30", "-q:v", "2", f"{T}/c/{i}_%03d.jpg"], check=True)
BG = Image.open(f"{T}/c/0_045.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(24))
BG = Image.blend(BG, Image.new("RGB", (W, H), GRAF), 0.75)
def ease(p): p = max(0, min(1, p)); return 1 - (1 - p) ** 3
def contorno(d, y, t, f, cor, a=255, sw=8):
    while d.textlength(t, font=f) > W - 90: f = bc(f.size - 4)
    w = d.textlength(t, font=f)
    d.text(((W - w) / 2, y), t, font=f, fill=cor + (a,), stroke_width=sw, stroke_fill=(17, 18, 20, a))
def selo(d, y, a=255, t="SEGUNDO UM ESTUDO QUE EU ACABEI DE INVENTAR:"):
    f = bc(44); tw = d.textlength(t, font=f)
    d.rounded_rectangle(((W - tw) / 2 - 26, y, (W + tw) / 2 + 26, y + 66), radius=14, fill=GOLD + (a,))
    d.text((W / 2, y + 34), t, font=f, fill=GRAF + (a,), anchor="mm")
def marca(d): d.text((W / 2, 1860), "@staroleo_rj", font=mrs(32), fill=(220, 221, 223, 220), anchor="mm")
def abertura(t):
    c = BG.copy(); d = ImageDraw.Draw(c, "RGBA")
    p = ease(t / 0.35)
    contorno(d, 620 + 20 * (1 - p), "SEGUNDO UM ESTUDO", bc(120), WHITE, int(255 * p))
    q = ease((t - 0.45) / 0.35)
    if q > 0:
        contorno(d, 760, "QUE EU ACABEI", bc(int(124 * (1.2 - 0.2 * q))), GOLD, int(255 * q), 9)
        contorno(d, 895, "DE INVENTAR…", bc(int(124 * (1.2 - 0.2 * q))), GOLD, int(255 * q), 9)
    r = ease((t - 1.3) / 0.3)
    if r > 0: d.text((W / 2, 1110), "(spoiler: o final é verdade)", font=mr(46), fill=(235, 236, 238, int(255 * r)), anchor="mm")
    marca(d); return c
def estudo(i, t):
    _, _, _, modo, l1, l2 = ESTUDOS[i]
    k = min(NF, max(1, int(t * FPS) + 1)); v = Image.open(f"{T}/c/{i}_{k:03d}.jpg").convert("RGB")
    if modo == "full":
        c = grad(v, top=760, top_a=225, bot=300, bot_a=120)
    else:
        c = BG.copy(); c.paste(v, (0, 760)); d0 = ImageDraw.Draw(c); hb = v.height
        d0.rectangle((0, 756, W, 760), fill=GOLD); d0.rectangle((0, 760 + hb, W, 764 + hb), fill=GOLD)
    d = ImageDraw.Draw(c, "RGBA")
    selo(d, 150)
    p1 = ease((t - 0.1) / 0.3); p2 = ease((t - 0.7) / 0.3)
    y = 270
    for s in l1:
        if p1 > 0: contorno(d, y - 14 * (1 - p1), s, bc(86), WHITE, int(255 * p1))
        y += 98
    for s in l2:
        if p2 > 0: contorno(d, y + 6, s, bc(int(94 * (1.15 - 0.15 * p2))), GOLD, int(255 * p2), 9)
        y += 104
    marca(d)
    if t < 0.06: c = Image.blend(c, Image.new("RGB", (W, H), WHITE), 0.3)
    return c
REAIS = ["Troca completa, com filtro novo", "Feita na máquina especializada", "Em até 10x sem juros",
         "Dezembro: higienização do ar grátis"]
def real(t):
    c = BG.copy(); d = ImageDraw.Draw(c, "RGBA")
    p = ease(t / 0.3)
    contorno(d, 330, "AGORA,", bc(int(110 * (1.2 - 0.2 * p))), WHITE, int(255 * p), 9)
    contorno(d, 450, "SEM INVENTAR NADA:", bc(int(110 * (1.2 - 0.2 * p))), GOLD, int(255 * p), 9)
    y = 680
    for i, txt in enumerate(REAIS):
        q = ease((t - 0.5 - 0.35 * i) / 0.3)
        if q > 0:
            d.rounded_rectangle((100, y, 184, y + 84), radius=15, fill=GOLD + (int(255 * q),))
            d.line([(118, y + 44), (136, y + 62), (166, y + 24)], fill=GRAF + (int(255 * q),), width=10, joint="curve")
            d.text((215, y + 42), txt, font=mr(46), fill=WHITE + (int(255 * q),), anchor="lm")
        y += 150
    r = ease((t - 2.1) / 0.3)
    if r > 0: d.text((W / 2, y + 40), "(a promoção do ar vale até 31/12)", font=mr(38), fill=MUTED + (int(255 * r),), anchor="mm")
    marca(d)
    if t < 0.06: c = Image.blend(c, Image.new("RGB", (W, H), WHITE), 0.3)
    return c
def fechamento(t):
    c = Image.new("RGB", (W, H), GRAF); p = ease(t / 0.4)
    l = LOGO.resize((420, round(LOGO.height * 420 / LOGO.width)))
    c.paste(l, ((W - 420) // 2, 360), l); d = ImageDraw.Draw(c)
    ctext(d, W, 730, "AQUI NA STAR", bc(130), WHITE)
    ctext(d, W, 865, "A GENTE RESOLVE.", bc(130), GOLD)
    ctext(d, W, 1040, "Troca completa do óleo do câmbio", mr(44), WHITE)
    ctext(d, W, 1100, "em até 10x sem juros", mrs(48), GOLD)
    pill(d, W / 2, 1260, f"WHATSAPP  {WA}", bc(66), GRAF, GOLD, padx=38, pady=20, center=True)
    ctext(d, W, 1400, END_ADDR, mr(40), MUTED)
    if p < 1: c = Image.blend(Image.new("RGB", (W, H), GRAF), c, p)
    return c
def quadro(t):
    if t < A1: return abertura(t)
    if t < E1: i = int((t - A1) // ED); return estudo(i, t - A1 - i * ED)
    if t < R1: return real(t - E1)
    return fechamento(t - R1)
if __name__ == "__main__":
    if len(sys.argv) > 1:   # prévia: python3 script 1.5 5.0 ...
        for s in sys.argv[1:]: quadro(float(s)).save(f"{T}/prev_{s}.jpg", quality=88)
        sys.exit()
    n = round(TOT * FPS)
    for i in range(n):
        quadro(i / FPS).save(f"{T}/f/{i:04d}.png", compress_level=1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{T}/f/%04d.png", "-i", AUD,
        "-filter_complex", f"[1:a]atrim=0:{TOT},afade=t=in:d=0.2,afade=t=out:st={TOT-1.0}:d=1.0,loudnorm=I=-14:TP=-1.5:LRA=9[a]",
        "-map", "0:v", "-map", "[a]", "-t", f"{TOT:.2f}", "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "16",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", OUT], check=True)
    print("ok", OUT, round(TOT, 2))
