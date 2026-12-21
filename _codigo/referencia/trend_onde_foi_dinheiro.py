#!/usr/bin/env python3
"""Trend "Where did all your money go?" (New Engen e Chatfuel, dez/2026: a pergunta na tela e, a cada bip da maquininha,
uma compra aparece) na versão Star: "Pra onde foi todo o seu dinheiro?" -> cada bip é uma parte da troca completa do
óleo do câmbio (máquina especializada, óleo na medida certa, filtro novo, gente que entende de câmbio) e o último bip é
a higienização do ar: R$ 0,00 (grátis na troca do óleo do câmbio até 31/12). Depois "E ainda em até 10x sem juros.
Dinheiro bem gasto." e o fechamento "Aqui na Star a gente resolve." + WhatsApp + endereço sem o bairro.
Reel 9:16, 0 crédito, sem gravação, sem cena de IA. Fontes: acervo das agências (_acervo/agencias/brutos:
maquina_hoche_nova_1 e mecanico_embaixo_carro, inéditos; régua de litros do visor_oleo_velho_novo depois de 9 s),
foto do filtro do Cronos e o Fernando com os sprays (reel_ar_gratis_dezembro, faixa 33,5% a 70%).
Bip sintetizado (2 tons) no começo de cada item; trilha paga trend_feriado; -14 LUFS; bt709.
Uso: python3 trend_onde_foi_dinheiro.py  (ou com tempos para prévia: python3 ... 1.0 3.5)"""
import os, sys, subprocess
REPO = os.path.expanduser("~/staroleo-instagram"); sys.path.insert(0, REPO + "/_codigo")
from star_lib import *
from PIL import Image, ImageDraw, ImageFilter
T = "/tmp/trend_dinheiro2"; os.makedirs(T + "/f", exist_ok=True); os.makedirs(T + "/c", exist_ok=True)
OUT = REPO + "/2026-12/trends/reel_trend_onde_foi_dinheiro.mp4"
AUD = REPO + "/_codigo/audio/trilha_trend_feriado.mp3"
AG = REPO + "/_acervo/agencias/brutos/"
AR = REPO + "/2026-12/lote-2026-12-05/reel_ar_gratis_dezembro.mp4"
FILTRO = REPO + "/2026-10/fontes/cronos/foto_filtro_novo_x_velho.jpg"
W, H, FPS = 1080, 1920, 30
END_ADDR = "Estr. dos Bandeirantes, 841"
# (fonte, início, filtro ffmpeg ou None p/ foto, modo, linha 1, linha 2, valor)
ITENS = [(AG + "maquina_hoche_nova_1.mp4", 0.3, "scale=1080:1920", "full", "TROCA NA MÁQUINA", "ESPECIALIZADA", None),
         (AG + "visor_oleo_velho_novo.mp4", 10.0, "scale=1080:1920", "full", "ÓLEO CERTO,", "NA MEDIDA CERTA", None),
         (FILTRO, 0, None, "foto", "FILTRO NOVO", "NO LUGAR DO VELHO", None),
         (AG + "mecanico_embaixo_carro.mp4", 0.0, "scale=1080:1920", "full", "QUEM ENTENDE", "DE CÂMBIO", None),
         (AR, 5.0, "crop=1080:701:0:643", "band", "HIGIENIZAÇÃO", "DO AR-CONDICIONADO", "R$ 0,00")]
A1 = 2.3; ID = 1.75
I1 = A1 + ID * len(ITENS)
R1 = I1 + 2.9
END = 3.5; TOT = R1 + END
NF = int(ID * FPS) + 2
for i, (src, t0, vf, modo, *_) in enumerate(ITENS):
    if modo == "foto" or os.path.exists(f"{T}/c/{i}_{NF:03d}.jpg"): continue
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-i", src, "-frames:v", str(NF),
                    "-vf", vf + ",fps=30", "-q:v", "2", f"{T}/c/{i}_%03d.jpg"], check=True)
FOTO = carregar(FILTRO)
BG = Image.open(f"{T}/c/1_020.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(26))
BG = Image.blend(BG, Image.new("RGB", (W, H), GRAF), 0.78)
def ease(p): p = max(0, min(1, p)); return 1 - (1 - p) ** 3
def contorno(d, y, t, f, cor, a=255, sw=8):
    while d.textlength(t, font=f) > W - 90: f = bc(f.size - 4)
    w = d.textlength(t, font=f)
    d.text(((W - w) / 2, y), t, font=f, fill=cor + (a,), stroke_width=sw, stroke_fill=(17, 18, 20, a))
def marca(d): d.text((W / 2, 1860), "@staroleo_rj", font=mrs(32), fill=(220, 221, 223, 220), anchor="mm")
def maquininha(d, t, n, valor):
    """Visor de maquininha de cartão com APROVADO, entra com um pulinho no bip."""
    p = ease(t / 0.18); s = 1.0 + 0.12 * (1 - p)
    w, h = int(520 * s), int(230 * s); x0, y0 = (W - w) // 2, 1330 - (h - 230) // 2
    d.rounded_rectangle((x0 + 10, y0 + 14, x0 + w + 10, y0 + h + 14), radius=34, fill=(0, 0, 0, 120))
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=34, fill=GRAF + (245,), outline=GOLD + (255,), width=6)
    d.text((x0 + 40, y0 + 34), f"STAR · ITEM {n}/5", font=mrs(int(30 * s)), fill=MUTED + (255,))
    cx, cy = x0 + 80, y0 + 140
    d.ellipse((cx - 44, cy - 44, cx + 44, cy + 44), fill=GOLD + (255,))
    d.line([(cx - 22, cy + 2), (cx - 6, cy + 20), (cx + 24, cy - 16)], fill=GRAF + (255,), width=11, joint="curve")
    if valor:
        d.text((x0 + 148, cy - 46), "APROVADO", font=bc(int(46 * s)), fill=WHITE + (255,))
        d.text((x0 + 148, cy - 2), valor, font=bc(int(64 * s)), fill=GOLD + (255,))
    else:
        d.text((x0 + 148, cy), "APROVADO", font=bc(int(70 * s)), fill=WHITE + (255,), anchor="lm")
def abertura(t):
    c = BG.copy(); d = ImageDraw.Draw(c, "RGBA")
    p = ease(t / 0.35)
    contorno(d, 650 + 20 * (1 - p), "PRA ONDE FOI", bc(130), WHITE, int(255 * p), 9)
    q = ease((t - 0.45) / 0.35)
    if q > 0:
        contorno(d, 800, "TODO O SEU", bc(int(134 * (1.2 - 0.2 * q))), GOLD, int(255 * q), 9)
        contorno(d, 945, "DINHEIRO?", bc(int(134 * (1.2 - 0.2 * q))), GOLD, int(255 * q), 9)
    r = ease((t - 1.3) / 0.3)
    if r > 0: d.text((W / 2, 1170), "(versão câmbio automático)", font=mr(46), fill=(235, 236, 238, int(255 * r)), anchor="mm")
    marca(d); return c
def item(i, t):
    src, t0, vf, modo, l1, l2, valor = ITENS[i]
    if modo == "foto":
        z = 1.0 + 0.06 * (t / ID)
        c = cover(FOTO, W, H, fy=0.5, zoom=z); c = grad(c, top=700, top_a=200, bot=700, bot_a=170)
    else:
        k = min(NF, max(1, int(t * FPS) + 1)); v = Image.open(f"{T}/c/{i}_{k:03d}.jpg").convert("RGB")
        if modo == "full":
            c = grad(v, top=700, top_a=210, bot=700, bot_a=170)
        else:
            c = BG.copy(); c.paste(v, (0, 520)); d0 = ImageDraw.Draw(c); hb = v.height
            d0.rectangle((0, 516, W, 520), fill=GOLD); d0.rectangle((0, 520 + hb, W, 524 + hb), fill=GOLD)
    d = ImageDraw.Draw(c, "RGBA")
    contorno(d, 200, l1, bc(104), WHITE, 255, 9)
    contorno(d, 318, l2, bc(104), GOLD, 255, 9)
    maquininha(d, t, i + 1, valor)
    if valor:
        q = ease((t - 0.45) / 0.25)
        if q > 0:
            tx = "GRÁTIS NA TROCA DO ÓLEO DO CÂMBIO · ATÉ 31/12"; f = bc(44); tw = d.textlength(tx, font=f)
            d.rounded_rectangle(((W - tw) / 2 - 24, 1610, (W + tw) / 2 + 24, 1676), radius=14, fill=(229, 57, 53, int(255 * q)))
            d.text((W / 2, 1644), tx, font=f, fill=WHITE + (int(255 * q),), anchor="mm")
    marca(d)
    if t < 0.05: c = Image.blend(c, Image.new("RGB", (W, H), WHITE), 0.35)
    return c
def resumo(t):
    c = BG.copy(); d = ImageDraw.Draw(c, "RGBA")
    p = ease(t / 0.3)
    contorno(d, 560, "E AINDA EM ATÉ", bc(int(112 * (1.2 - 0.2 * p))), WHITE, int(255 * p), 9)
    contorno(d, 690, "10X SEM JUROS.", bc(int(124 * (1.2 - 0.2 * p))), GOLD, int(255 * p), 9)
    q = ease((t - 0.9) / 0.35)
    if q > 0:
        contorno(d, 940, "DINHEIRO BEM GASTO:", bc(84), WHITE, int(255 * q))
        contorno(d, 1040, "CÂMBIO PRONTO PRA 2027.", bc(84), GOLD, int(255 * q))
    marca(d)
    if t < 0.05: c = Image.blend(c, Image.new("RGB", (W, H), WHITE), 0.3)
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
    if t < I1: i = int((t - A1) // ID); return item(i, t - A1 - i * ID)
    if t < R1: return resumo(t - I1)
    return fechamento(t - R1)
if __name__ == "__main__":
    if len(sys.argv) > 1:
        for s in sys.argv[1:]: quadro(float(s)).save(f"{T}/prev_{s}.jpg", quality=88)
        sys.exit()
    n = round(TOT * FPS)
    for i in range(n):
        quadro(i / FPS).save(f"{T}/f/{i:04d}.png", compress_level=1)
    # bip da maquininha: 2 tons curtos no começo de cada item
    bip = f"{T}/bip.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=f=1760:d=0.09", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono",
        "-f", "lavfi", "-i", "sine=f=2350:d=0.14", "-filter_complex",
        "[0]aresample=48000,volume=0.6[a];[1]atrim=0:0.05[s];[2]aresample=48000,volume=0.6,afade=t=out:st=0.08:d=0.06[b];[a][s][b]concat=n=3:v=0:a=1",
        bip], check=True)
    ts = [A1 + ID * i + 0.02 for i in range(len(ITENS))]
    ins = ["-i", bip] * len(ts)
    fc = f"[1:a]atrim=0:{TOT},afade=t=in:d=0.2,afade=t=out:st={TOT-1.0}:d=1.0,volume=0.8[m];"
    for k, t in enumerate(ts): fc += f"[{k+2}:a]adelay={int(t*1000)}|{int(t*1000)},apad[b{k}];"
    fc += "[m]" + "".join(f"[b{k}]" for k in range(len(ts))) + f"amix=inputs={len(ts)+1}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9[a]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{T}/f/%04d.png", "-i", AUD, *ins,
        "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-t", f"{TOT:.2f}", "-c:v", "libx264", "-profile:v", "high",
        "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", OUT], check=True)
    print("ok", OUT, round(TOT, 2))
