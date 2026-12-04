#!/usr/bin/env python3
"""Arte de contratação: 1 vaga de borracheiro (dez/2026). Feed 1080x1350 e story 1080x1920.

Uso:  python3 _codigo/referencia/vaga_borracheiro.py
Gera: 2026-12/vaga/vaga_borracheiro_feed.jpg e vaga_borracheiro_story.jpg
Para outra vaga, troque os textos no bloco DADOS.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from star_lib import *

RAIZ = os.path.abspath(os.path.join(AQUI, ".."))
SAIDA = os.path.join(RAIZ, "2026-12", "vaga"); os.makedirs(SAIDA, exist_ok=True)
LOGO_NOVO = Image.open(os.path.join(AQUI, "logo_novo.png")).convert("RGBA")
FOTO = os.path.join(RAIZ, "site", "cambio", "c4_maquina_elevador.jpg")
CARD = (30, 32, 36)

DADOS = dict(
    selo="ESTAMOS CONTRATANDO", cargo="BORRACHEIRO", vagas=None,   # ex.: "1 VAGA" mostra a caixa no canto de cima
    resumo="ALINHAMENTO · BALANCEAMENTO · TROCA DE ÓLEO",
    destaque=("SALÁRIO FIXO + ATÉ 20%", "de premiação por meta"),
    cards=("CARTEIRA ASSINADA", "ESCALA 5X2", "PASSAGEM"),
    requisitos=("Saber alinhar, balancear e trocar óleo de motor", "Saber dirigir (obrigatório)"),
    diferencial=("Diferencial: trocar óleo de câmbio", "automático na máquina"),
    horario=(("SEG A SEX", "8h às 17h ou 9h às 18h, com 1 folga"), ("SÁBADO", "8h às 14h, com 1 folga no mês")),
    cta="ENVIE SEU CURRÍCULO PELO WHATSAPP", fone="(21) 97254-0805",
    endereco="Estr. dos Bandeirantes, 841 · Taquara · Rio de Janeiro",
)

def logo_novo(c, w, x, y):
    l = LOGO_NOVO.resize((w, round(LOGO_NOVO.height * w / LOGO_NOVO.width)), Image.LANCZOS)
    c.paste(l, (int(x), int(y)), l); return l.height

def marca(d, x, y, f, estrela=False):
    """Marcador dourado alinhado à altura das letras: check ou estrela (diferencial)."""
    b = f.getbbox("X"); h = b[3] - b[1]; cy = y + b[1] + h / 2
    if estrela:
        import math
        r = h * 0.72; pts = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.42
            pts.append((x + r + rr * math.cos(a), cy + rr * math.sin(a)))
        d.polygon(pts, fill=GOLD)
    else:
        s = h * 0.42
        d.line([(x + 2, cy), (x + 2 + s * 0.8, cy + s * 0.8), (x + 2 + s * 2.2, cy - s * 0.9)], fill=GOLD, width=max(7, int(h * 0.24)), joint="curve")

def vaga(W, H, out, oy=0, foto_h=500):
    """oy = quanto o conteúdo desce (no story, 250 px em cima e 340 embaixo ficam livres para a interface)."""
    D = DADOS; M = 52; L = W - 2 * M
    c = Image.new("RGB", (W, H), GRAF)
    # Foto real da oficina no topo, escurecida (zoom à esquerda tira o telefone pintado na parede)
    fh = oy + foto_h; ft = cover(carregar(FOTO), W, fh, fy=0.50, fx=0.0, zoom=1.14)
    ft = Image.blend(ft, Image.new("RGB", ft.size, GRAF), 0.58)
    c.paste(grad(ft, top=oy + 260, top_a=215), (0, 0))
    g = Image.new("L", (1, H), 0)
    for y in range(H):
        t = (y - (oy + foto_h * 0.30)) / (foto_h * 0.70); g.putpixel((0, y), int(255 * min(1, max(0, t)) ** 1.1))
    c = Image.composite(Image.new("RGB", (W, H), GRAF), c, g.resize((W, H)))
    d = ImageDraw.Draw(c); d.rectangle((0, 0, W, 12), fill=GOLD)

    # Logo (+ caixa com o número de vagas, se informado)
    lh = logo_novo(c, 240, M - 4, oy + 38)
    if D["vagas"]:
        f = bc(46); tw = d.textlength(D["vagas"], font=f)
        pill(d, W - M - tw - 52, oy + 66, D["vagas"], f, GRAF, GOLD, padx=26, pady=13)

    # Título
    y = oy + 38 + lh + 22
    y = pill(d, M, y, D["selo"], bc(50), GRAF, GOLD, padx=26, pady=12)
    s = 196
    while d.textlength(D["cargo"], font=bc(s)) > L: s -= 2
    d.text((M - 4, y - s * 0.13), D["cargo"], font=bc(s), fill=WHITE); y += round(s * 0.93)
    s2 = 52
    while d.textlength(D["resumo"], font=bcb(s2)) > L: s2 -= 1
    d.text((M, y), D["resumo"], font=bcb(s2), fill=GOLD); y += s2 + 30

    # O que a Star oferece: destaque dourado + três cartões
    hd = 132; d.rounded_rectangle((M, y, W - M, y + hd), radius=14, fill=GOLD)
    ctext(d, W, y - 2, D["destaque"][0], bc(84), GRAF); ctext(d, W, y + 84, D["destaque"][1], mr(32), GRAF); y += hd + 14
    n = len(D["cards"]); cw = (L - 14 * (n - 1)) / n; hc = 82; f = bc(37)
    for i, t in enumerate(D["cards"]):
        x0 = M + i * (cw + 14); d.rounded_rectangle((x0, y, x0 + cw, y + hc), radius=12, fill=CARD, outline=GOLD, width=3)
        d.text((x0 + (cw - d.textlength(t, font=f)) / 2, y + 17), t, font=f, fill=WHITE)
    y += hc + 26

    # Requisitos
    d.text((M, y), "O QUE PRECISA", font=bcb(38), fill=GOLD); y += 50
    f = mr(36); xt = M + 58
    for t in D["requisitos"]:
        marca(d, M, y, f); d.text((xt, y), t, font=f, fill=WHITE); y += 53
    marca(d, M, y, f, estrela=True)
    for t in D["diferencial"]: d.text((xt, y), t, font=f, fill=WHITE); y += 47
    y += 12; d.rectangle((M, y, W - M, y + 2), fill=(58, 60, 64)); y += 16

    # Horário
    f = mr(35); fl = bcb(40); lw = max(d.textlength(a, font=fl) for a, _ in D["horario"]) + 24
    for a, b in D["horario"]:
        d.text((M, y - 3), a, font=fl, fill=GOLD); d.text((M + lw, y), b, font=f, fill=WHITE); y += 51
    y += 14

    # Chamada: currículo pelo WhatsApp + endereço
    hc = 140; d.rounded_rectangle((M, y, W - M, y + hc), radius=14, fill=GOLD)
    ctext(d, W, y + 10, D["cta"], bcb(42), GRAF); ctext(d, W, y + 46, D["fone"], bc(84), GRAF); y += hc + 14
    ctext(d, W, y, D["endereco"], mrs(31), MUTED); y += 44
    limite = H - (340 if oy else 0)
    assert y <= limite, f"conteúdo passou do limite: {y} > {limite}"
    c.save(out, quality=93); return out, y, limite

if __name__ == "__main__":
    print(vaga(1080, 1350, os.path.join(SAIDA, "vaga_borracheiro_feed.jpg")))
    print(vaga(1080, 1920, os.path.join(SAIDA, "vaga_borracheiro_story.jpg"), oy=235, foto_h=560))
