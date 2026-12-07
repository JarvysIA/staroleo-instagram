#!/usr/bin/env python3
"""Trend "Christmas list" (Later, 04/12/2026: abre com "não sei o que te dar de Natal" e mostra a lista de desejos)
na versão Star: "Não sabe o que dar de Natal pro seu carro? A lista do câmbio". Reel 9:16, 0 crédito, sem gravação,
sem cena de IA. 4 itens com caixinha que ganha o check, cada um sobre a faixa do meio (sem legenda) dos reels já
publicados: óleo certo (Motul do Cronos), filtro novo (foto do Cronos, filtro novo x velho), troca na máquina
especializada (Creta) e higienização do ar grátis em dezembro (Fernando com os sprays, reel de 05/12). Lista completa
e fechamento "Aqui na Star a gente resolve." com a campanha, 10x sem juros, WhatsApp e endereço sem o bairro.
Trilha paga trend_feriado, -14 LUFS, bt709. Uso: python3 trend_lista_natal.py"""
import os, sys, subprocess
REPO = os.path.expanduser("~/staroleo-instagram"); sys.path.insert(0, REPO + "/_codigo")
from star_lib import *
from PIL import Image, ImageDraw, ImageFilter
T = "/tmp/trend_lista"; os.makedirs(T + "/f", exist_ok=True); os.makedirs(T + "/c", exist_ok=True)
OUT = REPO + "/2026-12/trends/reel_trend_lista_natal.mp4"
AUD = REPO + "/_codigo/audio/trilha_trend_feriado.mp3"
C = REPO + "/2026-10/lote-2026-10-23/reel_cronos_ramone_v2.mp4"
K = REPO + "/2026-10/lote-2026-10-26/reel_creta_tampa_frontal.mp4"
AR = REPO + "/2026-12/lote-2026-12-05/reel_ar_gratis_dezembro.mp4"
FILTRO = REPO + "/2026-10/fontes/cronos/foto_filtro_novo_x_velho.jpg"
W, H, FPS = 1080, 1920, 30
END_ADDR = "Estr. dos Bandeirantes, 841"
SY, SH = 560, 787        # faixa do meio
A1 = 2.8                 # abertura
ID = 2.4                 # cada item
ITENS = [("video", C, 10.0, "crop=1080:787:0:480", "ÓLEO CERTO", "PRO SEU CÂMBIO"),
         ("foto", FILTRO, 0, None, "FILTRO NOVO", "NO LUGAR DO VELHO"),
         ("video", K, 21.0, "crop=1080:787:0:480", "TROCA COMPLETA", "NA MÁQUINA ESPECIALIZADA"),
         ("video", AR, 5.0, "crop=852:620:114:640,scale=1080:787", "HIGIENIZAÇÃO DO AR", "GRÁTIS EM DEZEMBRO")]
CURTO = ["Óleo certo pro seu câmbio", "Filtro novo no lugar do velho", "Troca completa na máquina", "Higienização do ar grátis"]
I1 = A1 + ID * len(ITENS)
L1 = I1 + 2.2            # lista completa
END = 3.6; TOT = L1 + END
NF = int(ID * FPS) + 2
for i, (tipo, src, t0, vf, *_ ) in enumerate(ITENS):
    if tipo == "video" and not os.path.exists(f"{T}/c/{i}_{NF:03d}.jpg"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-i", src, "-frames:v", str(NF),
                        "-vf", vf + ",fps=30", "-q:v", "2", f"{T}/c/{i}_%03d.jpg"], check=True)
FOTO = cover(carregar(FILTRO), int(W * 1.15), int(SH * 1.15), fy=0.45)
BG = cover(carregar(REPO + "/2026-10/fontes/cronos/foto_carter_limpo_motul.jpg"), W, H).filter(ImageFilter.GaussianBlur(22))
BG = Image.blend(BG, Image.new("RGB", (W, H), GRAF), 0.72)
def ease(p): p = max(0, min(1, p)); return 1 - (1 - p) ** 3
def contorno(d, y, t, f, cor, a=255, sw=8):
    while d.textlength(t, font=f) > W - 80: f = bc(f.size - 4)
    w = d.textlength(t, font=f)
    d.text(((W - w) / 2, y), t, font=f, fill=cor + (a,), stroke_width=sw, stroke_fill=(17, 18, 20, a))
def caixa(d, x, y, s, check, a=255):
    d.rounded_rectangle((x, y, x + s, y + s), radius=int(s * 0.18), outline=GOLD + (a,), width=max(4, s // 12),
                        fill=(GOLD + (a,)) if check > 0 else None)
    if check > 0:
        p1 = (x + s * 0.22, y + s * 0.52); p2 = (x + s * 0.43, y + s * 0.72); p3 = (x + s * 0.80, y + s * 0.28)
        if check < 0.5:
            k = check / 0.5; d.line([p1, (p1[0] + (p2[0] - p1[0]) * k, p1[1] + (p2[1] - p1[1]) * k)], fill=GRAF + (a,), width=s // 8)
        else:
            k = (check - 0.5) / 0.5
            d.line([p1, p2, (p2[0] + (p3[0] - p2[0]) * k, p2[1] + (p3[1] - p2[1]) * k)], fill=GRAF + (a,), width=s // 8, joint="curve")
def selo_lista(d, y, a=255):
    t = "LISTA DE NATAL DO SEU CÂMBIO"; f = bc(50); tw = d.textlength(t, font=f)
    d.rounded_rectangle(((W - tw) / 2 - 30, y, (W + tw) / 2 + 30, y + 74), radius=16, fill=GOLD + (a,))
    d.text((W / 2, y + 38), t, font=f, fill=GRAF + (a,), anchor="mm")
def marca(d): d.text((W / 2, 1860), "@staroleo_rj", font=mrs(32), fill=(220, 221, 223, 220), anchor="mm")
def abertura(t):
    c = BG.copy(); d = ImageDraw.Draw(c, "RGBA")
    p = ease(t / 0.35)
    contorno(d, 560 + 20 * (1 - p), "NÃO SABE O QUE DAR", bc(112), WHITE, int(255 * p))
    contorno(d, 690 + 20 * (1 - p), "DE NATAL", bc(112), WHITE, int(255 * p))
    q = ease((t - 0.5) / 0.35)
    if q > 0: contorno(d, 820, "PRO SEU CARRO?", bc(int(124 * (1.2 - 0.2 * q))), GOLD, int(255 * q), 9)
    r = ease((t - 1.5) / 0.3)
    if r > 0:
        d.text((W / 2, 1060), "a gente fez a lista", font=mr(52), fill=(235, 236, 238, int(255 * r)), anchor="mm")
        selo_lista(d, 1150, int(255 * r))
    marca(d); return c
def item(i, t):
    tipo, src, _, _, l1, l2 = ITENS[i]
    c = Image.new("RGB", (W, H), GRAF)
    if tipo == "video":
        k = min(NF, max(1, int(t * FPS) + 1)); v = Image.open(f"{T}/c/{i}_{k:03d}.jpg").convert("RGB")
    else:
        z = t / ID; bw, bh = FOTO.size; dx = int((bw - W) * (0.2 + 0.6 * z)); dy = (bh - SH) // 2
        v = FOTO.crop((dx, dy, dx + W, dy + SH))
    c.paste(v, (0, SY)); d = ImageDraw.Draw(c, "RGBA")
    d.rectangle((0, SY - 4, W, SY), fill=GOLD); d.rectangle((0, SY + SH, W, SY + SH + 4), fill=GOLD)
    selo_lista(d, 200)
    d.text((W / 2, 360), f"ITEM {i + 1} DE {len(ITENS)}", font=bcb(52), fill=MUTED, anchor="mm")
    p1 = ease((t - 0.1) / 0.3); p2 = ease((t - 0.35) / 0.3)
    s = 96; f1 = bc(84)
    while d.textlength(l1, font=f1) > W - 260: f1 = bc(f1.size - 4)
    tw = d.textlength(l1, font=f1); x0 = (W - tw - s - 30) / 2
    if p1 > 0:
        caixa(d, x0, 1405, s, ease((t - 0.9) / 0.45), int(255 * p1))
        d.text((x0 + s + 30, 1405 + s / 2), l1, font=f1, fill=WHITE + (int(255 * p1),), anchor="lm",
               stroke_width=6, stroke_fill=GRAF + (int(255 * p1),))
    if p2 > 0: contorno(d, 1535, l2, bc(80), GOLD, int(255 * p2))
    marca(d)
    if t < 0.06: c = Image.blend(c, Image.new("RGB", (W, H), WHITE), 0.3)
    return c
def lista(t):
    c = BG.copy(); d = ImageDraw.Draw(c, "RGBA")
    selo_lista(d, 330)
    y = 560
    for i, txt in enumerate(CURTO):
        p = ease((t - 0.12 * i) / 0.3)
        caixa(d, 110, y, 84, 1.0, int(255 * p))
        d.text((230, y + 42), txt, font=mr(50), fill=WHITE + (int(255 * p),), anchor="lm")
        y += 150
    q = ease((t - 0.8) / 0.3)
    if q > 0: contorno(d, y + 70, "LISTA COMPLETA.", bc(int(118 * (1.2 - 0.2 * q))), GOLD, int(255 * q), 9)
    marca(d); return c
def fechamento(t):
    c = Image.new("RGB", (W, H), GRAF); p = ease(t / 0.4)
    l = LOGO.resize((420, round(LOGO.height * 420 / LOGO.width)))
    c.paste(l, ((W - 420) // 2, 330), l); d = ImageDraw.Draw(c)
    ctext(d, W, 690, "AQUI NA STAR", bc(130), WHITE)
    ctext(d, W, 825, "A GENTE RESOLVE.", bc(130), GOLD)
    ctext(d, W, 1000, "Trocou o óleo do câmbio em dezembro,", mr(42), WHITE)
    ctext(d, W, 1056, "ganha a higienização do ar · até 31/12", mr(42), WHITE)
    ctext(d, W, 1125, "em até 10x sem juros", mrs(48), GOLD)
    pill(d, W / 2, 1270, f"WHATSAPP  {WA}", bc(66), GRAF, GOLD, padx=38, pady=20, center=True)
    ctext(d, W, 1410, END_ADDR, mr(40), MUTED)
    if p < 1: c = Image.blend(Image.new("RGB", (W, H), GRAF), c, p)
    return c
def quadro(t):
    if t < A1: return abertura(t)
    if t < I1: i = int((t - A1) // ID); return item(i, t - A1 - i * ID)
    if t < L1: return lista(t - I1)
    return fechamento(t - L1)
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
