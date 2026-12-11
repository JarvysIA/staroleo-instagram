#!/usr/bin/env python3
"""Story de aviso: sábado 12/12 fechamos às 12h (confraternização de final de ano).

Uso:  python3 _codigo/referencia/story_aviso_confraternizacao.py
Gera: 2026-12/avisos/story_aviso_1212_fechamos_12h.jpg
Para outro aviso de horário, troque os textos no bloco DADOS.
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from star_lib import *

RAIZ = os.path.abspath(os.path.join(AQUI, ".."))
SAIDA = os.path.join(RAIZ, "2026-12", "avisos"); os.makedirs(SAIDA, exist_ok=True)
LOGO_NOVO = Image.open(os.path.join(AQUI, "logo_novo.png")).convert("RGBA")
CARD = (30, 32, 36)

DADOS = dict(
    selo="AVISO AOS CLIENTES", dia="NESTE SÁBADO, 12/12",
    linha1="FECHAREMOS", linha2="ÀS 12H",
    motivo=("Confraternização de final de ano", "da equipe Star"),
    info=(("SÁBADO, 12/12", "Atendimento das 8h às 12h"), ("SEGUNDA, 14/12", "Voltamos no horário normal")),
    cta="Precisa do carro pronto antes? Chame no WhatsApp", fone=WA,
)

def estrela(d, cx, cy, r, cor, giro=0.0):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + giro + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=cor)

def confete(c, faixas, n=70, semente=12, livre=None):
    """Estrelas e confetes dourados bem discretos, só nas faixas (y0, y1) indicadas."""
    rnd = random.Random(semente); cam = Image.new("RGBA", c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(cam)
    for _ in range(n):
        y0, y1 = rnd.choice(faixas); x = rnd.uniform(20, c.width - 20); y = rnd.uniform(y0, y1)
        if livre and livre[0] < x < livre[2] and livre[1] < y < livre[3]: continue   # não passa por cima do logo
        a = rnd.randint(40, 150); cor = rnd.choice([GOLD, GOLD, (255, 226, 130), WHITE]) + (a,)
        if rnd.random() < 0.45: estrela(d, x, y, rnd.uniform(9, 30), cor, rnd.uniform(0, 1.2))
        else:
            w, h = rnd.uniform(10, 22), rnd.uniform(5, 9); t = rnd.uniform(0, math.pi); co, si = math.cos(t), math.sin(t)
            d.polygon([(x + sx * w * co - sy * h * si, y + sx * w * si + sy * h * co) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=cor)
    return Image.alpha_composite(c.convert("RGBA"), cam).convert("RGB")

def story(out):
    D = DADOS; W, H = SW, SH; M = 70
    c = Image.new("RGB", (W, H), GRAF)
    # brilho dourado suave atrás do horário
    g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).ellipse((W / 2 - 620, 560, W / 2 + 620, 1160), fill=46)
    c = Image.composite(Image.new("RGB", (W, H), GOLD), c, g.filter(ImageFilter.GaussianBlur(170)))
    c = confete(c, [(40, 250), (250, 470), (1600, 1890)], n=76, livre=(250, 225, 830, 520))
    d = ImageDraw.Draw(c); d.rectangle((0, 0, W, 12), fill=GOLD)

    # 250 px em cima e 340 embaixo ficam livres para a interface do Instagram
    lw = 260; l = LOGO_NOVO.resize((lw, round(LOGO_NOVO.height * lw / LOGO_NOVO.width)), Image.LANCZOS)
    c.paste(l, ((W - lw) // 2, 262), l); y = 262 + l.height + 32
    y = pill(d, W / 2, y, D["selo"], bc(50), GRAF, GOLD, padx=32, pady=15, center=True) + 26
    ctext(d, W, y, D["dia"], bcb(78), WHITE); y += 84
    s = 204
    while d.textlength(D["linha1"], font=bc(s)) > W - 2 * M: s -= 2
    ctext(d, W, y - s * 0.10, D["linha1"], bc(s), WHITE); y += round(s * 0.92) + 24   # folga para a crase
    s = 280
    ctext(d, W, y - s * 0.13, D["linha2"], bc(s), GOLD); y += round(s * 0.92) + 10

    # motivo, entre duas linhas com estrela
    cy = y + 10; d.rectangle((M + 110, cy - 1, W / 2 - 46, cy + 1), fill=(88, 76, 30)); d.rectangle((W / 2 + 46, cy - 1, W - M - 110, cy + 1), fill=(88, 76, 30))
    estrela(d, W / 2, cy, 22, GOLD); y += 42
    ctext(d, W, y, D["motivo"][0], mr(48), WHITE); y += 60
    ctext(d, W, y, D["motivo"][1], mr(48), GOLD); y += 76

    # como fica o atendimento
    hc = 76 * len(D["info"]) + 30; d.rounded_rectangle((M, y, W - M, y + hc), radius=16, fill=CARD, outline=(70, 62, 28), width=2)
    fl = bcb(46); f = mr(36); lw = max(d.textlength(a, font=fl) for a, _ in D["info"]) + 30; yy = y + 24
    for a, b in D["info"]:
        d.text((M + 36, yy - 4), a, font=fl, fill=GOLD); d.text((M + 36 + lw, yy + 4), b, font=f, fill=WHITE); yy += 76
    y += hc + 24
    ctext(d, W, y, D["cta"], mrs(34), MUTED); y += 46
    ctext(d, W, y, D["fone"], bc(60), WHITE); y += 70
    assert y <= H - 340, f"conteúdo passou da área livre do story: {y}"
    c.save(out, quality=93); return out, y

if __name__ == "__main__":
    print(story(os.path.join(SAIDA, "story_aviso_1212_fechamos_12h.jpg")))
