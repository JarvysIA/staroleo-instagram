#!/usr/bin/env python3
"""Trend "Honest out-of-office replies" (New Engen, atualização de 25/12/2026: a resposta automática "honesta", sem
filtro) na versão Star: "Mensagem automática HONESTA da Star". Reel 9:16, 16 s, sem gravação, sem cena de IA.
Uma conversa no visual da Star (grafite e dourado, sem imitar a tela de nenhum aplicativo): o cliente pergunta se o
tranco na troca de marcha é normal e as respostas automáticas vão caindo, uma por "plim": não é normal, mas tem jeito;
a gente vai perguntar quando foi a última troca do óleo do câmbio; avaliação do óleo do câmbio grátis; troca a partir
de R$ 599,90 em até 10x sem juros; manda modelo e ano, orçamento em até 3 minutos (horário comercial). Fechamento
"Aqui na Star a gente resolve." + WhatsApp + endereço sem o bairro. Sem garantia, sem campanha do ar, sem horário de feriado.
Fundo: quadro desfocado do acervo das agências (mecanico_embaixo_carro) com zoom lento.
Trilha NOVA da biblioteca: _codigo/audio/trilha_divertida.mp3 (ElevenLabs eleven_music_v2_5, 28/12/2026, 120 créditos;
humor = divertida; o reel anterior, de 30/12, usou trend_feriado). Plim sintetizado em cada mensagem. -14 LUFS, bt709.
Uso: python3 trend_mensagem_honesta.py   (prévia de quadros: python3 ... 3.0 9.0 14.0)"""
import os, sys, subprocess
REPO = os.path.expanduser("~/staroleo-instagram"); sys.path.insert(0, REPO + "/_codigo")
from star_lib import *
from PIL import Image, ImageDraw, ImageFilter
T = "/tmp/claude-0/honesta"; os.makedirs(T + "/f", exist_ok=True)
OUT = REPO + "/2027-01/trends/reel_trend_mensagem_honesta.mp4"
AUD = REPO + "/_codigo/audio/trilha_divertida.mp3"
BGSRC = REPO + "/_acervo/agencias/brutos/mecanico_embaixo_carro.mp4"
W, H, FPS = 1080, 1920, 30
END_ADDR = "Estr. dos Bandeirantes, 841"
TOT = 16.0; FIM = 12.6  # card final a partir de FIM
# (tempo, lado, texto)  lado: 'c' cliente (direita, branco), 's' Star (esquerda, grafite com borda dourada), 'h' aviso
MSGS = [(0.9, "c", "Oi! Meu carro tá dando um tranco na troca de marcha. É normal?"),
        (2.6, "h", "RESPOSTA AUTOMÁTICA HONESTA"),
        (3.2, "s", "Não é normal. Mas calma: tem jeito."),
        (4.9, "s", "E sim, a gente vai perguntar quando foi a última troca do óleo do câmbio. Toda vez."),
        (7.0, "s", "Avaliação do óleo do câmbio: grátis."),
        (8.6, "s", "Troca a partir de R$ 599,90, em até 10x sem juros."),
        (10.3, "s", "Manda o modelo e o ano do carro. Orçamento em até 3 minutos (horário comercial).")]

subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.0", "-i", BGSRC, "-frames:v", "1", "-vf", "scale=1080:1920", f"{T}/bg.png"], check=True)
BG0 = Image.open(f"{T}/bg.png").convert("RGB").filter(ImageFilter.GaussianBlur(22))
BG0 = Image.blend(BG0, Image.new("RGB", BG0.size, GRAF), 0.55)
LOGO_S = LOGO.resize((170, round(LOGO.height * 170 / LOGO.width)))
F_MSG = mr(42); F_HDR = bc(40)
CX0, CX1 = 70, W - 70  # área do chat
CY0, CY1 = 470, 1560

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

def bolha(texto, lado):
    """Desenha uma bolha num RGBA próprio e devolve a imagem."""
    d0 = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    if lado == "h":
        tw = d0.textlength(texto, font=F_HDR); im = Image.new("RGBA", (int(tw) + 56, 64), (0, 0, 0, 0))
        d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, im.width - 1, 63), radius=32, fill=GOLD + (255,))
        d.text((im.width / 2, 33), texto, font=F_HDR, fill=GRAF, anchor="mm"); return im
    maxw = 700
    linhas = quebrar(d0, texto, F_MSG, maxw - 64)
    lw = max(d0.textlength(l, font=F_MSG) for l in linhas)
    bw, bh = int(lw) + 64, 40 + 56 * len(linhas)
    im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if lado == "c":
        d.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=30, fill=(255, 255, 255, 255))
        cor = GRAF
    else:
        d.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=30, fill=(32, 33, 37, 255), outline=GOLD + (255,), width=4)
        cor = WHITE
    for i, l in enumerate(linhas): d.text((32, 22 + i * 56), l, font=F_MSG, fill=cor)
    return im

BOLHAS = [bolha(t, l) for _, l, t in MSGS]
GAP = 26

def chat(t):
    """Imagem da conversa no tempo t (bolhas entram com pulinho; rola para cima quando enche)."""
    vis = [(i, m) for i, m in enumerate(MSGS) if t >= m[0]]
    alturas = [BOLHAS[i].height for i, _ in vis]
    total = sum(alturas) + GAP * max(0, len(alturas) - 1)
    # rolagem suave: alvo = quanto passou da área
    def tot_ate(k): return sum(BOLHAS[j].height for j in range(k)) + GAP * max(0, k - 1)
    alvo = max(0, total - (CY1 - CY0))
    if vis:
        k = len(vis); prev = max(0, tot_ate(k - 1) - (CY1 - CY0)); p = ease((t - vis[-1][1][0]) / 0.35)
        off = prev + (alvo - prev) * p
    else: off = 0
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    y = CY0 - off
    for (i, m), h in zip(vis, alturas):
        b = BOLHAS[i]; p = ease((t - m[0]) / 0.28)
        s = 0.6 + 0.4 * p
        bb = b.resize((max(1, int(b.width * s)), max(1, int(b.height * s))))
        if p < 1: bb.putalpha(bb.getchannel("A").point(lambda a: int(a * p)))
        if m[1] == "c": x = CX1 - bb.width
        elif m[1] == "h": x = (W - bb.width) // 2
        else: x = CX0
        yy = int(y + (b.height - bb.height) / 2)
        if yy + bb.height > CY0 + 30: layer.alpha_composite(bb, (int(x), yy))
        y += h + GAP
    # corta acima da área do chat (some por baixo do cabeçalho)
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((0, 456, W, H), fill=255)
    a = Image.composite(layer.getchannel("A"), Image.new("L", (W, H), 0), m); layer.putalpha(a)
    return layer

def base(t):
    z = 1.0 + 0.06 * (t / TOT)
    w2, h2 = int(W * z), int(H * z)
    bg = BG0.resize((w2, h2)).crop(((w2 - W) // 2, (h2 - H) // 2, (w2 - W) // 2 + W, (h2 - H) // 2 + H))
    return bg

def topo(c, t):
    d = ImageDraw.Draw(c)
    ctext(d, W, 150, "MENSAGEM AUTOMÁTICA", bc(98), WHITE)
    ctext(d, W, 250, "HONESTA DA STAR", bc(98), GOLD)
    # cabeçalho do \"contato\"
    d.rounded_rectangle((CX0, 380, CX1, 450), radius=20, fill=(24, 25, 28))
    c.paste(LOGO_S, (CX0 + 22, 415 - LOGO_S.height // 2), LOGO_S)
    d.ellipse((CX1 - 210, 408, CX1 - 194, 424), fill=(76, 200, 110))
    d.text((CX1 - 182, 416), "online", font=mr(30), fill=MUTED, anchor="lm")
    ctext(d, W, H - 150, "@staroleo_rj", mr(30), MUTED)

def final(t):
    c = Image.new("RGB", (W, H), GRAF); d = ImageDraw.Draw(c)
    p = ease((t - FIM) / 0.4)
    l = LOGO.resize((360, round(LOGO.height * 360 / LOGO.width))); c.paste(l, ((W - 360) // 2, 420), l)
    ctext(d, W, 700, "AQUI NA STAR", bc(150), WHITE)
    ctext(d, W, 850, "A GENTE RESOLVE.", bc(150), GOLD)
    ctext(d, W, 1060, "Troca do óleo do câmbio em até 10x sem juros", mr(38), WHITE)
    pill(d, W / 2, 1170, f"WHATSAPP  {WA}", bc(70), GRAF, GOLD, padx=40, pady=18, center=True)
    ctext(d, W, 1290, END_ADDR, mr(40), MUTED)
    if p < 1:
        prev = quadro_chat(t).convert("RGB"); c = Image.blend(prev, c, p)
    return c

def quadro_chat(t):
    c = base(t).convert("RGBA"); c.alpha_composite(chat(t)); c = c.convert("RGB"); topo(c, t); return c

def quadro(t):
    return final(t) if t >= FIM else quadro_chat(t)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        for s in sys.argv[1:]: quadro(float(s)).save(f"{T}/prev_{s}.jpg", quality=88)
        sys.exit()
    n = round(TOT * FPS)
    for i in range(n): quadro(i / FPS).save(f"{T}/f/{i:04d}.png", compress_level=1)
    plim = f"{T}/plim.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=f=1320:d=0.07", "-f", "lavfi", "-i", "sine=f=1980:d=0.16",
        "-filter_complex", "[0]aresample=48000,volume=0.45[a];[1]aresample=48000,volume=0.45,afade=t=out:st=0.06:d=0.1[b];[a][b]concat=n=2:v=0:a=1",
        plim], check=True)
    ts = [m[0] + 0.02 for m in MSGS]
    ins = ["-i", plim] * len(ts)
    fc = f"[1:a]atrim=0:{TOT},afade=t=in:d=0.2,afade=t=out:st={TOT-1.2}:d=1.2,volume=0.75[m];"
    for k, t in enumerate(ts): fc += f"[{k+2}:a]adelay={int(t*1000)}|{int(t*1000)},apad[b{k}];"
    fc += "[m]" + "".join(f"[b{k}]" for k in range(len(ts))) + f"amix=inputs={len(ts)+1}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9[a]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{T}/f/%04d.png", "-i", AUD, *ins,
        "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-t", f"{TOT:.2f}", "-c:v", "libx264", "-profile:v", "high",
        "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", OUT], check=True)
    print("ok", OUT, TOT)
