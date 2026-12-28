#!/usr/bin/env python3
"""Trend "Tongue-in-cheek resolution carousels" (New Engen, guia de Ano Novo 2027) + "2027 me" (Your Social Team, 21/12):
na versão Star, "Resoluções de 2027 do seu câmbio automático", com o próprio câmbio falando. Carrossel 1080x1350,
7 slides, 0 crédito, sem gravação, sem cena de IA, sem número inventado.
Capa (Pajero na vala, carro livre a partir de 01/01); 4 resoluções numeradas (trocar de marcha macio, aguentar o
trânsito do Rio, ir na máquina com o adaptador certo, ser cuidado por quem entende de câmbio); slide "Só tem uma
condição" com o intervalo confirmado pelo Fernando (40 mil km filtro embarcado / 50 mil km com acesso ao filtro);
CTA com avaliação grátis, troca a partir de R$ 599,90 em até 10x sem juros, "Aqui na Star a gente resolve.", WhatsApp
e endereço sem o bairro. Sem a campanha do ar (acabou em 31/12), sem garantia, sem horário de feriado.
Fotos: acervo das agências (mecanico_embaixo_carro, maquina_hoche_detalhe, kit_adaptadores_1, mecanico_protetor_carter_2).
Uso: python3 trend_resolucoes_2027.py"""
import os, sys, subprocess
REPO = os.path.expanduser("~/staroleo-instagram"); sys.path.insert(0, REPO + "/_codigo")
from star_lib import *
from PIL import Image, ImageDraw
O = REPO + "/2027-01/trends/"; os.makedirs(O, exist_ok=True)
T = "/tmp/claude-0/resol"; os.makedirs(T, exist_ok=True)
W, H = 1080, 1350
B = REPO + "/_acervo/agencias/brutos/"
PAJ = REPO + "/2026-12/fontes/carro_1216/foto_pajero_vala.jpg"
END_ADDR = "Estr. dos Bandeirantes, 841"
N = 7

def frame(src, t, nome):
    p = f"{T}/{nome}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1", p], check=True)
    return grade(Image.open(p).convert("RGB"))

def topo(c, n):
    d = ImageDraw.Draw(c)
    d.text((60, 52), "RESOLUÇÕES 2027", font=bc(40), fill=WHITE)
    t = f"{n:02d}/{N:02d}"; d.text((W - 60 - d.textlength(t, font=bc(40)), 52), t, font=bc(40), fill=GOLD)

def rodape(c):
    l = LOGO.resize((150, round(LOGO.height * 150 / LOGO.width))); c.paste(l, ((W - 150) // 2, H - 92), l)

def selo_num(c, n, cx=W - 170, cy=740):
    d = ImageDraw.Draw(c)
    d.ellipse((cx - 95, cy - 95, cx + 95, cy + 95), fill=GOLD, outline=GRAF, width=8)
    d.text((cx, cy - 52), "Nº", font=bc(40), fill=GRAF, anchor="mm")
    d.text((cx, cy + 18), str(n), font=bc(100), fill=GRAF, anchor="mm")

def slide_item(foto, n, num, titulo, sub, out, fy=0.5):
    c = Image.new("RGB", (W, H), GRAF)
    ph = cover(foto, W - 120, 680, fy=fy)
    m = Image.new("L", ph.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, ph.width, ph.height), radius=34, fill=255)
    c.paste(ph, (60, 140), m)
    selo_num(c, num, cy=800)
    d = ImageDraw.Draw(c)
    d.text((60, 860), "EM 2027 EU PROMETO…", font=bc(44), fill=GOLD)
    y = 915
    for linha in titulo:
        f = bc(92)
        while d.textlength(linha, font=f) > W - 120: f = bc(f.size - 4)
        d.text((60, y), linha, font=f, fill=WHITE); y += 96
    for linha in quebrar(d, sub, mr(36), W - 120):
        d.text((60, y + 12), linha, font=mr(36), fill=MUTED); y += 48
    topo(c, n); rodape(c); c.save(out, quality=93)

def capa(foto, out):
    c = cover(foto, W, H, fy=0.35)
    c = grad(c, top=260, top_a=190, bot=900, bot_a=240, full=0.35)
    d = ImageDraw.Draw(c)
    pill(d, 60, 690, "FELIZ 2027", bc(42), GRAF, GOLD, padx=24, pady=10)
    y = 780
    for linha, cor in [("AS RESOLUÇÕES", WHITE), ("DE 2027 DO SEU", WHITE), ("CÂMBIO AUTOMÁTICO", GOLD)]:
        f = bc(118)
        while d.textlength(linha, font=f) > W - 120: f = bc(f.size - 4)
        d.text((60, y), linha, font=f, fill=cor, stroke_width=4, stroke_fill=GRAF); y += 122
    d.text((60, y + 18), "(ele mesmo escreveu)   ARRASTA  >>", font=bc(44), fill=WHITE)
    topo(c, 1); c.save(out, quality=93)

def condicao(n, out):
    c = Image.new("RGB", (W, H), GRAF); d = ImageDraw.Draw(c)
    ctext(d, W, 170, "SÓ TEM", bc(130), WHITE)
    ctext(d, W, 300, "UMA CONDIÇÃO:", bc(130), GOLD)
    ctext(d, W, 470, "Você trocar o meu óleo no prazo.", mrs(46), WHITE)
    y = 600
    for t1, t2 in [("FILTRO INTERNO, SEM ACESSO", "a cada 40 mil km"), ("COM ACESSO AO FILTRO", "a cada 50 mil km, com filtro novo")]:
        d.rounded_rectangle((90, y, W - 90, y + 170), radius=26, outline=GOLD, width=5)
        ctext(d, W, y + 28, t1, bc(54), GOLD)
        ctext(d, W, y + 98, t2, mr(42), WHITE); y += 205
    ctext(d, W, 1040, "Não sabe qual é o seu? A Star avalia.", mr(40), MUTED)
    d.text((W - 90, 1130), "— assinado: seu câmbio", font=bc(48), fill=WHITE, anchor="ra")
    topo(c, n); rodape(c); c.save(out, quality=93)

def cta(n, out):
    c = Image.new("RGB", (W, H), GRAF); d = ImageDraw.Draw(c)
    ctext(d, W, 160, "COMEÇA 2027 COM", bc(118), WHITE)
    ctext(d, W, 285, "O CÂMBIO EM DIA", bc(118), GOLD)
    y = 480
    for txt in ["Avaliação do óleo do câmbio grátis", "Troca completa, na máquina",
                "A partir de R$ 599,90", "Em até 10x sem juros"]:
        d.rounded_rectangle((100, y, 174, y + 74), radius=14, fill=GOLD)
        d.line([(116, y + 38), (132, y + 54), (160, y + 20)], fill=GRAF, width=9, joint="curve")
        d.text((205, y + 37), txt, font=mr(42), fill=WHITE, anchor="lm"); y += 110
    ctext(d, W, 960, "Aqui na Star a gente resolve.", mrs(48), WHITE)
    pill(d, W / 2, 1070, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=34, pady=16, center=True)
    ctext(d, W, 1165, END_ADDR, mr(36), MUTED)
    topo(c, n); rodape(c); c.save(out, quality=93)

if __name__ == "__main__":
    pj = grade(carregar(PAJ))
    capa(pj, O + "resolucoes_01.jpg")
    slide_item(frame(B + "mecanico_embaixo_carro.mp4", 2.3, "embaixo"), 2, 1, ["TROCAR DE MARCHA", "MACIO, SEM TRANCO."],
               "Nada de solavanco na hora de passar a marcha.", O + "resolucoes_02.jpg", fy=0.45)
    slide_item(frame(B + "maquina_hoche_detalhe.mp4", 2.9, "hoche"), 3, 2, ["AGUENTAR O TRÂNSITO", "DO RIO SEM RECLAMAR."],
               "Para e anda, calor e engarrafamento: com óleo novo eu dou conta.", O + "resolucoes_03.jpg", fy=0.35)
    slide_item(frame(B + "kit_adaptadores_1.mp4", 2.7, "kit"), 4, 3, ["SÓ IR NA MÁQUINA", "COM O ADAPTADOR CERTO."],
               "Cada câmbio tem o seu encaixe. Na Star tem a maleta inteira.", O + "resolucoes_04.jpg")
    slide_item(frame(B + "mecanico_protetor_carter_2.mp4", 2.5, "protetor"), 5, 4, ["SÓ DEIXAR QUEM ENTENDE", "DE CÂMBIO MEXER EM MIM."],
               "Troca completa, feita por quem faz isso todo dia.", O + "resolucoes_05.jpg", fy=0.4)
    condicao(6, O + "resolucoes_06.jpg")
    cta(7, O + "resolucoes_07.jpg")
    folha_previa([O + f"resolucoes_0{i}.jpg" for i in range(1, 8)], T + "/previa.jpg")
    print("ok")
