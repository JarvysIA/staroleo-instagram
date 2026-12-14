#!/usr/bin/env python3
"""Trend "Please stop asking Santa" (New Engen, 11/12/2026: "Please stop asking Santa for an awesome ___" sobre um clipe
de trabalho) na versão Star, para a véspera de Natal (24/12): "Por favor, parem de pedir pro Papai Noel um câmbio sem
tranco…" Reel 9:16, 0 crédito novo, sem gravação. Abre com a cena de IA JÁ PAGA do Fernando de gorro segurando a carta
em branco (2026-11/fontes/trend_papai_noel/carta.jpg), com o pedido escrito na carta; depois "quem realiza esse pedido
são os duendes da Star" em 4 cortes de serviço já publicados (VW de 27/11 em tela cheia; Mobil no funil do Peugeot 2008 e
visor do ix35 de 08/12, faixa limpa); volta o Fernando "Pode pedir à vontade. Feliz Natal!"; fechamento "Aqui na Star
a gente resolve." + 10x sem juros + higienização do ar grátis até 31/12 + WhatsApp + endereço sem o bairro.
Sem prometer horário de feriado. Trilha paga trend_feriado, -14 LUFS, bt709. Marcar no Buffer como feito com IA.
Uso: python3 trend_pedido_papai_noel.py [tempos para prévia]"""
import os, sys, subprocess
REPO = os.path.expanduser("~/staroleo-instagram"); sys.path.insert(0, REPO + "/_codigo")
from star_lib import *
from PIL import Image, ImageDraw, ImageFilter
T = "/tmp/trend_noel"; os.makedirs(T + "/f", exist_ok=True); os.makedirs(T + "/c", exist_ok=True)
OUT = REPO + "/2026-12/trends/reel_trend_pedido_papai_noel.mp4"
AUD = REPO + "/_codigo/audio/trilha_trend_feriado.mp3"
FER = REPO + "/2026-11/fontes/trend_papai_noel/carta.jpg"
VW = REPO + "/2026-11/lote-2026-11-27/reel_cortes_cambio_tokyo_sem_audio.mp4"
P08 = REPO + "/2026-12/lote-2026-12-08/reel_peugeot2008_ja_passou_voz.mp4"
IX = REPO + "/2026-12/lote-2026-12-08/reel_ix35_ja_passou_voz.mp4"
W, H, FPS = 1080, 1920, 30
END_ADDR = "Estr. dos Bandeirantes, 841"
FULL = "scale=1242:2208,crop=1080:1920:81:260"
BAND = "crop=1080:883:0:384,scale=1188:971,crop=1080:971:54:0"
CORTES = [(VW, 1.0, FULL, "full", "O CÁRTER DESCE"),
          (VW, 7.55, FULL, "full", "O ÓLEO VELHO SAI"),
          (P08, 7.4, BAND, "band", "O ÓLEO CERTO ENTRA"),
          (IX, 13.0, BAND, "band", "NA MÁQUINA, NÍVEL CONFERIDO")]
A1 = 3.6                 # pedido
CD = 1.25                # cada corte
C1 = A1 + CD * len(CORTES)
V1 = C1 + 2.4            # volta do Fernando
END = 3.8; TOT = V1 + END
NF = int(CD * FPS) + 2
for i, (src, t0, vf, *_ ) in enumerate(CORTES):
    if not os.path.exists(f"{T}/c/{i}_{NF:03d}.jpg"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-i", src, "-frames:v", str(NF),
                        "-vf", vf + ",fps=30", "-q:v", "2", f"{T}/c/{i}_%03d.jpg"], check=True)
# carta: escreve o pedido no papel em branco (papel ~ x 540-1028, y 1300-1960 na foto de 1536x2752)
img = carregar(FER).convert("RGB"); dc = ImageDraw.Draw(img); tinta = (28, 40, 92)
cx = 786
def linha(y, t, f):
    while dc.textlength(t, font=f) > 440: f = bc(f.size - 2)
    dc.text((cx, y), t, font=f, fill=tinta, anchor="mm")
linha(1395, "QUERIDO PAPAI NOEL,", bcb(48))
linha(1490, "EU QUERO UM", bc(66)); linha(1570, "CÂMBIO", bc(92)); linha(1665, "SEM TRANCO", bc(84))
dc.line([(600, 1730), (972, 1730)], fill=GOLD, width=6)
linha(1785, "obrigado :)", mr(40))
BASE = cover(img, int(W * 1.2), int(H * 1.2), fy=0.2, fx=0.5)
BG = Image.open(f"{T}/c/2_010.jpg").convert("RGB").resize((W, H)).filter(ImageFilter.GaussianBlur(26))
BG = Image.blend(BG, Image.new("RGB", (W, H), GRAF), 0.72)
def ease(p): p = max(0, min(1, p)); return 1 - (1 - p) ** 3
def contorno(d, y, t, f, cor, a=255, sw=8):
    while d.textlength(t, font=f) > W - 90: f = bc(f.size - 4)
    w = d.textlength(t, font=f)
    d.text(((W - w) / 2, y), t, font=f, fill=cor + (a,), stroke_width=sw, stroke_fill=(17, 18, 20, a))
def marca(d): d.text((W / 2, 1860), "@staroleo_rj", font=mrs(32), fill=(220, 221, 223, 220), anchor="mm")
def fernando(z):
    bw, bh = BASE.size; cw, ch = int(bw / z), int(bh / z)
    x0 = (bw - cw) // 2; y0 = int((bh - ch) * 0.05)
    return BASE.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BICUBIC)
def pedido(t):
    c = grad(fernando(1.0 + 0.05 * t / A1), top=520, top_a=215, bot=200, bot_a=120)
    d = ImageDraw.Draw(c, "RGBA")
    p = ease(t / 0.35)
    contorno(d, 120 - 14 * (1 - p), "POR FAVOR, PAREM DE PEDIR", bc(84), WHITE, int(255 * p))
    contorno(d, 215 - 14 * (1 - p), "PRO PAPAI NOEL", bc(84), WHITE, int(255 * p))
    q = ease((t - 0.7) / 0.3)
    if q > 0: contorno(d, 318, "UM CÂMBIO SEM TRANCO…", bc(int(98 * (1.2 - 0.2 * q))), GOLD, int(255 * q), 9)
    marca(d); return c
def corte(i, t):
    _, _, _, modo, rot = CORTES[i]
    k = min(NF, max(1, int(t * FPS) + 1)); v = Image.open(f"{T}/c/{i}_{k:03d}.jpg").convert("RGB")
    if modo == "full":
        c = grad(v, top=560, top_a=225, bot=520, bot_a=200)
    else:
        c = BG.copy(); c.paste(v, (0, 520)); d0 = ImageDraw.Draw(c)
        d0.rectangle((0, 516, W, 520), fill=GOLD); d0.rectangle((0, 520 + v.height, W, 524 + v.height), fill=GOLD)
    d = ImageDraw.Draw(c, "RGBA")
    contorno(d, 140, "…QUEM REALIZA ESSE PEDIDO", bc(80), WHITE)
    contorno(d, 235, "SÃO OS DUENDES DA STAR", bc(92), GOLD, 255, 9)
    p = ease(t / 0.2)
    f = bc(70); tw = d.textlength(rot, font=f)
    d.rounded_rectangle(((W - tw) / 2 - 30, 1560, (W + tw) / 2 + 30, 1650), radius=16, fill=GRAF + (int(235 * p),))
    d.text((W / 2, 1606), rot, font=f, fill=WHITE + (int(255 * p),), anchor="mm")
    marca(d)
    if t < 0.05: c = Image.blend(c, Image.new("RGB", (W, H), WHITE), 0.3)
    return c
def volta(t):
    c = grad(fernando(1.12 + 0.05 * t / (V1 - C1)), top=420, top_a=200, bot=200, bot_a=120)
    d = ImageDraw.Draw(c, "RGBA"); p = ease(t / 0.3)
    contorno(d, 130, "PODE PEDIR À VONTADE.", bc(int(100 * (1.2 - 0.2 * p))), WHITE, int(255 * p), 9)
    q = ease((t - 0.5) / 0.3)
    if q > 0: contorno(d, 250, "FELIZ NATAL!", bc(int(130 * (1.2 - 0.2 * q))), GOLD, int(255 * q), 9)
    marca(d)
    if t < 0.05: c = Image.blend(c, Image.new("RGB", (W, H), WHITE), 0.3)
    return c
def fechamento(t):
    c = Image.new("RGB", (W, H), GRAF); p = ease(t / 0.4)
    l = LOGO.resize((420, round(LOGO.height * 420 / LOGO.width)))
    c.paste(l, ((W - 420) // 2, 330), l); d = ImageDraw.Draw(c)
    ctext(d, W, 690, "AQUI NA STAR", bc(130), WHITE)
    ctext(d, W, 825, "A GENTE RESOLVE.", bc(130), GOLD)
    ctext(d, W, 1000, "Troca completa do óleo do câmbio", mr(44), WHITE)
    ctext(d, W, 1060, "em até 10x sem juros", mrs(48), GOLD)
    ctext(d, W, 1135, "Em dezembro, higienização do ar grátis · até 31/12", mr(36), WHITE)
    pill(d, W / 2, 1280, f"WHATSAPP  {WA}", bc(66), GRAF, GOLD, padx=38, pady=20, center=True)
    ctext(d, W, 1420, END_ADDR, mr(40), MUTED)
    if p < 1: c = Image.blend(Image.new("RGB", (W, H), GRAF), c, p)
    return c
def quadro(t):
    if t < A1: return pedido(t)
    if t < C1: i = int((t - A1) // CD); return corte(i, t - A1 - i * CD)
    if t < V1: return volta(t - C1)
    return fechamento(t - V1)
if __name__ == "__main__":
    if len(sys.argv) > 1:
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
